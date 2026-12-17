"""从已归档的标题重建报告图表，离线执行。"""
import json
from pathlib import Path
from collections import Counter
from src.topics import classify, TOPICS
from PIL import Image, ImageDraw, ImageFont
from src.spider import prepare
from src.analysis import analyze, generate_wordcloud, find_font

out = Path('figures')
out.mkdir(exist_ok=True)
rows = json.loads(Path('sample.json').read_text(encoding='utf8'))
items, stats, real = prepare(rows)
assert real and len(items) == 60 and all(s['count']==15 for s in stats)
counts = analyze(items)
print(len(counts),sum(counts.values()),counts.most_common(10))
unique = list(dict.fromkeys(i['title'] for i in items))
print(len(unique), analyze(unique).most_common(5))
for j, name in enumerate(['']+[s['source'] for s in stats]):
    c = analyze(items, {name:3})
    sub = analyze([i for i in items if i['source']==name])
    print(name, len(sub),sum(sub.values()), c.most_common(6),sum(v==2 for v in c.values()))
    generate_wordcloud(c, out/f'cloud{j}.png')
img = Image.new('RGB',(1200,570),'white')
d = ImageDraw.Draw(img)
font = ImageFont.truetype(find_font(),30)
for j,(w,n) in enumerate(counts.most_common(10)):
    y=10+j*55
    d.text((10,y),w,font=font,fill='#16334b')
    d.rounded_rectangle((200,y+4,200+90*n,y+36),5,fill='#13766c' if j<3 else '#48789a')
    d.text((220+90*n,y),str(n),font=font,fill='#16334b')
img.save(out/'frequency.png')

# 各平台均有 15 条，横轴一格代表一条标题。
palette = ['#175980','#157466','#624f95','#a54633','#8b506b',
           '#286783','#685024','#3f6832','#895700','#536172']
chart = Image.new('RGB',(1500,570),'white')
pen = ImageDraw.Draw(chart)
for j, stat in enumerate(stats):
    name = stat['source']
    values = Counter(classify(i['title'])['topic'] for i in items if i['source']==name)
    y = 10+j*84
    x = 150
    pen.text((6,y+13),name,font=font,fill='#16334b')
    for topic,color in zip(TOPICS,palette):
        width = 89*values[topic]
        if width:
            pen.rectangle((x,y,x+width-3,y+66),fill=color)
            pen.text((x+width/2,y+31),str(values[topic]),font=font,anchor='mm',fill='white')
            x += width
for j,(topic,color) in enumerate(zip(TOPICS,palette)):
    x,y = 10+j%4*370,365+j//4*65
    pen.rectangle((x,y+6,x+29,y+35),fill=color)
    pen.text((x+44,y),topic,font=font,fill='#16334b')
chart.save(out/'topics.png')
