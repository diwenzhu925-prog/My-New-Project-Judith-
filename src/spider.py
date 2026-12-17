import re
import json
import requests
from bs4 import BeautifulSoup

# 网络失败或全部抓不到时使用的示例数据（仅供演示，非真实热搜）
FALLBACK_TITLES = [
    "人工智能大会今日召开", "全球气温再创新高", "股市最新动态",
    "新能源车销量上涨", "高考成绩陆续公布",
]

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
      'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36')


def _session():
    """统一的 Session：关闭 trust_env，绕过系统/VPN 残留的代理设置。"""
    s = requests.Session()
    s.trust_env = False
    s.headers.update({'User-Agent': UA, 'Accept-Language': 'zh-CN,zh;q=0.9'})
    return s


# ---------- 各平台抓取 ----------

def _collect_hot_words(obj, out):
    """递归遍历 JSON，收集含 word 字段的热搜条目（用于百度）。"""
    if isinstance(obj, dict):
        word = obj.get('word')
        if isinstance(word, str) and word.strip() and (
                'hotScore' in obj or 'desc' in obj or 'rawUrl' in obj or 'query' in obj):
            out.append(word.strip())
        for v in obj.values():
            _collect_hot_words(v, out)
    elif isinstance(obj, list):
        for item in obj:
            _collect_hot_words(item, out)


def fetch_baidu():
    """百度热搜实时榜。"""
    url = "https://top.baidu.com/board?tab=realtime"
    r = _session().get(url, headers={'Referer': 'https://top.baidu.com/'}, timeout=10)
    r.raise_for_status()
    r.encoding = r.apparent_encoding or 'utf-8'
    words = []
    for raw in re.findall(r'<!--s-data:(.*?)-->', r.text, re.S):
        try:
            data = json.loads(raw.strip())
        except (json.JSONDecodeError, ValueError):
            continue
        _collect_hot_words(data, words)
    # 兜底：直接抓标题元素
    if not words:
        soup = BeautifulSoup(r.text, 'html.parser')
        words = [el.get_text().strip()
                 for el in soup.select('.c-single-text-ellipsis') if el.get_text().strip()]
    return words


def fetch_weibo():
    """微博热搜榜。"""
    url = "https://weibo.com/ajax/side/hotSearch"
    r = _session().get(url, headers={'Referer': 'https://weibo.com/'}, timeout=10)
    r.raise_for_status()
    data = r.json().get('data', {})
    return [item['word'] for item in data.get('realtime', []) if item.get('word')]


def fetch_bilibili():
    """哔哩哔哩全站排行榜（取视频标题）。"""
    s = _session()
    # 先访问首页拿到 buvid3 等 Cookie，否则接口会被风控拦截（code -352）
    try:
        s.get('https://www.bilibili.com/', timeout=10)
    except Exception:
        pass
    url = "https://api.bilibili.com/x/web-interface/ranking/v2?rid=0&type=all"
    r = s.get(url, headers={'Referer': 'https://www.bilibili.com/'}, timeout=10)
    r.raise_for_status()
    lst = r.json().get('data', {}).get('list', [])
    return [v['title'] for v in lst if v.get('title')]


def fetch_toutiao():
    """今日头条热榜。"""
    url = "https://www.toutiao.com/hot-event/hot-board/?origin=toutiao_pc"
    r = _session().get(url, headers={'Referer': 'https://www.toutiao.com/'}, timeout=10)
    r.raise_for_status()
    lst = r.json().get('data', [])
    return [item['Title'] for item in lst if item.get('Title')]


# 数据源清单：(平台名, 抓取函数)
SOURCES = [
    ("百度", fetch_baidu),
    ("微博", fetch_weibo),
    ("B站", fetch_bilibili),
    ("头条", fetch_toutiao),
]



def collect():
    from datetime import datetime, timedelta, timezone
    rows = []
    for name, fetch in SOURCES:
        stamp = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
        try:
            titles = fetch()[:15]
        except Exception as error:
            print(name, type(error).__name__)
            titles = []
        rows.append(dict(source=name, time=stamp, titles=titles))
    return rows


def prepare(rows):
    items, stats = [], []
    for row in rows:
        titles = list(dict.fromkeys(t.strip() for t in row["titles"] if t.strip()))
        name = row["source"]
        stats.append(dict(source=name, count=len(titles), time=row["time"]))
        items.extend(dict(source=name, title=t) for t in titles)
    return items, stats, bool(items)


def get_hot_all():
    items, stats, real = prepare(collect())
    if not real:
        items = [dict(source="示例", title=t) for t in FALLBACK_TITLES]
    return items, stats, real


def get_news():
    items, _, real = get_hot_all()
    return [item["title"] for item in items], real
