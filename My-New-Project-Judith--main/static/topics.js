const renderTopics = (() => {
  const source = document.querySelector('#topicSource');
  const bars = document.querySelector('#breakdown');
  const list = document.querySelector('#titles');
  const review = document.querySelector('#review');
  const label = document.querySelector('#reviewLabel');
  const edits = new Map();
  const status = document.querySelector('#saveState');
  let storageKey, metadata;
  document.querySelector('#exportTopics').onclick = () => {
    const records = rows.map(r => ({...r, manual: edits.get(r.id) || null,
      final: edits.get(r.id) || r.topic}));
    const url = URL.createObjectURL(new Blob([JSON.stringify({...metadata, records}, null, 2)],
      {type:'application/json'}));
    const link = document.createElement('a');
    link.href = url;
    link.download = 'topics-' + metadata.dataset.slice(0,12) + '.json';
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 30000);
  };
  let batchId, filter = '', rows, topics;

  function draw() {
    const pool = rows.filter(r => !source.value || r.source === source.value);
    const category = r => edits.get(r.id) || r.topic;
    const counts = new Map(topics.map(t => [t, 0]));
    for (const row of pool) counts.set(category(row), counts.get(category(row)) + 1);
    if (!counts.get(filter)) filter = '';
    bars.replaceChildren();
    const sorted = [...counts].filter(([,n]) => n).sort((a,b) => b[1]-a[1]);
    for (const [name,n] of [['',pool.length], ...sorted]) {
      const button = document.createElement('button');
      const pct = (100*n/pool.length).toFixed(1) + '%';
      button.style.setProperty('--pct', pct);
      button.textContent = (name || '全部') + '　' + n + ' 条 · ' + pct;
      button.setAttribute('aria-pressed', String(name === filter));
      button.onclick = () => {
        filter = name;
        review.open = true;
        draw();
        list.scrollTop = 0;
      };
      bars.append(button);
    }
    const visible = pool.filter(r => !filter || category(r) === filter);
    label.textContent = (filter || '全部议题') + ' · 查看标题与分类依据（' + visible.length + ' 条）';
    list.replaceChildren();
    for (const row of visible) {
      const li = document.createElement('li');
      const tag = document.createElement('span');
      tag.className = 'tag';
      tag.textContent = row.source;
      const evidence = document.createElement('small');
      const hits = Object.entries(row.matches).map(([k,v]) => k + '（' + v.join('、') + '）');
      evidence.textContent = '自动分类为' + row.topic + ' · ' + (hits.join('，') || '未命中关键词');
      const select = document.createElement('select');
      select.setAttribute('aria-label', '修订议题 ' + row.title);
      select.add(new Option('自动 · ' + row.topic, ''));
      for (const t of topics) select.add(new Option(t, t));
      select.value = edits.get(row.id) || '';
      select.onchange = () => {
        if (select.value) edits.set(row.id, select.value);
        else edits.delete(row.id);
        try {
          if (edits.size) localStorage.setItem(storageKey, JSON.stringify([...edits]));
          else localStorage.removeItem(storageKey);
          status.textContent = '已保存 ' + edits.size + ' 条修订';
        } catch {
          status.textContent = '浏览器存储不可用，请导出修订';
        }
        draw();
      };
      li.append(tag, row.title, evidence, select);
      list.append(li);
    }
  }

  source.onchange = () => { filter = ''; draw(); list.scrollTop = 0; };
  return data => {
    rows = data.titles.map((row,id) => ({...row,id}));
    topics = data.topics;
    metadata = {dataset:data.dataset, mode:data.mode, stats:data.stats};
    if (!data.batch || batchId !== data.batch) {
      edits.clear();
      batchId = data.batch;
      storageKey = 'topics:v1:' + data.dataset;
      try {
        for (const [id,topic] of JSON.parse(localStorage.getItem(storageKey) || '[]')) {
          if (rows[id] && topics.includes(topic)) edits.set(id, topic);
        }
        status.textContent = edits.size ? '已恢复 ' + edits.size + ' 条修订' : '';
      } catch {
        status.textContent = '修订读取失败，请检查浏览器存储';
      }
      filter = '';
      source.replaceChildren(new Option('全部平台',''));
      for (const s of new Set(rows.map(r => r.source))) source.add(new Option(s,s));
      review.open = false;
    }
    draw();
  };
})();
