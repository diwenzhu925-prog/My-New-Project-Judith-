"""运行 python app.py 后访问 http://127.0.0.1:5000/"""
import hashlib
import base64
import json
from io import BytesIO
from pathlib import Path
from uuid import uuid4
from threading import Lock

from flask import Flask, jsonify, render_template, request
from src.spider import get_hot_all, prepare
from src.topics import TOPICS, classify
from src.analysis import analyze, generate_wordcloud

app = Flask(__name__)
batches = {}
lock = Lock()


@app.route('/')
def index():
    return render_template('index.html')


def result(items, stats, real, mode, batch=None, top=''):
    if top and not any(i['source'] == top for i in items):
        return jsonify(error='该平台没有数据，请选择等权或其他平台'), 400
    counts = analyze(items, {top: 3} if top else {})
    if not counts:
        return jsonify(error='请提供含两个字以上有效词语的文本'), 400
    image = generate_wordcloud(counts, BytesIO()).getvalue()
    labeled = [{**item, **classify(item["title"])} for item in items]
    digest = hashlib.sha256(json.dumps([mode, stats, items], sort_keys=True).encode()).hexdigest()
    return jsonify(dataset=digest, titles=labeled, topics=TOPICS, stats=stats, is_real=real, mode=mode, batch=batch,
                   top=top, top10=[dict(word=w, count=n) for w,n in counts.most_common(10)],
                   image='data:image/png;base64,' + base64.b64encode(image).decode())


@app.route('/api/generate')
def generate():
    key = request.args.get('batch')
    if key:
        with lock:
            data = batches.get(key)
        if not data:
            return jsonify(error='样本已过期，请重新载入'), 410
    else:
        if request.args.get('sample'):
            path = Path(__file__).with_name('sample.json')
            data = (*prepare(json.loads(path.read_text(encoding='utf8'))), 'sample')
        else:
            data = (*get_hot_all(), 'live')
        key = uuid4().hex
        with lock:
            if len(batches) >= 32:
                batches.pop(next(iter(batches)))
            batches[key] = data
    return result(*data, key, request.args.get('top', '') if data[2] else '')


@app.post('/api/custom')
def custom():
    text = (request.get_json(silent=True) or {}).get('text', '')
    items = [dict(title=line.strip(), source='自定义') for line in text.splitlines() if line.strip()]
    return result(items, [], False, 'custom')


if __name__ == '__main__':
    app.run()
