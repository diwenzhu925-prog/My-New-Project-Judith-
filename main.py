from src.spider import get_news
from src.analysis import make_cloud

if __name__ == "__main__":
    print("🚀 正在抓取全网热搜（百度/微博/B站/头条）...")
    titles, is_real = get_news()
    source = "真实全网热搜" if is_real else "内置示例数据（未抓到真实热搜）"
    print(f"📰 抓取到 {len(titles)} 条标题（来源：{source}）：")
    print(titles)
    
    print("☁️ 正在生成词云...")
    make_cloud(titles)
    print("🎉 大功告成！请查看 output 文件夹里的图片。")