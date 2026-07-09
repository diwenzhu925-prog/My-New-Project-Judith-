import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import os

def make_cloud(titles):
    # 1. 合并文字
    text = ''.join(titles)
    
    # 2. 中文分词
    words = jieba.cut(text)
    
    # 3. 去掉“的、了、是”等无意义词（停用词）
    stopwords = {'的', '了', '是', '在', '我', '有', '和', '就', '不', '人', '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好', '自己', '这', '与', '或', '且', '等', '吧', '吗', '呢'}
    clean_words = [w for w in words if w not in stopwords and len(w) > 1] 
    from collections import Counter
    word_counts = Counter(clean_words)
    print("📊 新闻高频词 TOP 10（议程设置雏形）：")
    for word, count in word_counts.most_common(10):
        print(f"   {word}: {count} 次") 
   
    # 4. 设置中文字体（Mac系统自带的字体路径）
    font_path = '/System/Library/Fonts/PingFang.ttc'
    if not os.path.exists(font_path):
        font_path = '/System/Library/Fonts/STHeiti Light.ttc'  # 备选字体
    
    # 5. 生成词云图
    wc = WordCloud(font_path=font_path, background_color='white', width=800, height=600)
    wc.generate(' '.join(clean_words))
    
    # 6. 保存到 output 文件夹
    if not os.path.exists('output'):
        os.makedirs('output')
    wc.to_file('output/wordcloud.png')
    print("✅ 词云图片已保存到：output/wordcloud.png")
    
    # 7. 在屏幕上弹窗显示图片
    plt.imshow(wc)
    plt.axis('off')
    plt.show()