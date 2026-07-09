from src.spider import get_news
from src.analysis import make_cloud

if __name__ == "__main__":
    print("🚀 正在抓取新闻标题...")
    titles = get_news()
    print(f"📰 抓取到 {len(titles)} 条标题：")
    print(titles)
    
    print("☁️ 正在生成词云...")
    make_cloud(titles)
    print("🎉 大功告成！请查看 output 文件夹里的图片。")