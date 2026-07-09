import requests
from bs4 import BeautifulSoup

def get_news():
    # 目标：百度新闻首页
    url = "https://news.baidu.com/"
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}
    titles = []
    
    try:
        r = requests.get(url, headers=headers, timeout=5)
        r.encoding = 'utf-8'
        soup = BeautifulSoup(r.text, 'html.parser')
        
        # 抓取热点新闻标题（针对百度新闻的结构）
        for a in soup.select('div.hotnews a'): 
            t = a.get_text().strip()
            if t:
                titles.append(t)
        
        # 如果上面的没抓到，就换一种通用抓法（兜底）
        if not titles:
            for a in soup.find_all('a', limit=30):
                t = a.get_text().strip()
                if len(t) > 5:  # 过滤掉短文字和乱码
                    titles.append(t)
                    
    except Exception as e:
        print("网络请求失败，使用内置示例数据", e)
        # 防止初学者因网络问题报错，先给点假数据顶替
        titles = ["人工智能大会今日召开", "全球气温再创新高", "股市最新动态", "新能源车销量上涨", "高考成绩陆续公布"]
    
    # 只返回前15条，避免太乱
    return titles[:15]