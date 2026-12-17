import jieba
from wordcloud import WordCloud
from collections import Counter
import os

jieba.add_word("中美元首", freq=100000)

# 停用词表（无意义词）
STOPWORDS = {'的', '了', '是', '在', '我', '有', '和', '就', '不', '人', '都', '一', '一个',
             '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好',
             '自己', '这', '与', '或', '且', '等', '吧', '吗', '呢'}


def find_font():
    """自动识别 Windows / Mac / Linux 上的中文字体路径。"""
    font_candidates = [
        r'C:\Windows\Fonts\msyh.ttc',        # Windows 微软雅黑
        r'C:\Windows\Fonts\msyhbd.ttc',      # Windows 微软雅黑 加粗
        r'C:\Windows\Fonts\simhei.ttf',      # Windows 黑体
        '/System/Library/Fonts/PingFang.ttc',        # macOS 苹方
        '/System/Library/Fonts/STHeiti Light.ttc',   # macOS 备选
        '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',  # Linux 文泉驿
    ]
    return next((f for f in font_candidates if os.path.exists(f)), None)


def analyze(items, weights=None):
    """
    分词 + 去停用词 + 加权词频统计。
    items   —— [{'title':..., 'source':...}, ...] 或纯字符串列表
    weights —— {平台名: 权重倍数}，例如 {'微博': 3}。未指定的平台默认权重 1。
    返回 word_counts（Counter，已按权重放大）。
    """
    weights = weights or {}
    word_counts = Counter()

    for it in items:
        if isinstance(it, dict):
            title = it.get('title', '')
            source = it.get('source', '')
        else:
            title, source = it, ''
        weight = weights.get(source, 1)

        for word in jieba.cut(title):
            if word not in STOPWORDS and len(word) > 1 and any(c.isalpha() for c in word):
                word_counts[word] += weight

    return word_counts


def generate_wordcloud(word_counts, output_path='output/wordcloud.png'):
    """根据加权词频生成词云图并保存，返回保存路径。"""
    font_path = find_font()
    if font_path is None:
        print("⚠️ 未找到中文字体，词云中文可能显示为方框")

    wc = WordCloud(font_path=font_path, background_color='white',
                   width=960, height=600, random_state=42, colormap="viridis")

    if word_counts:
        wc.generate_from_frequencies(dict(word_counts))
    else:
        raise ValueError("没有符合筛选条件的词语")

    if hasattr(output_path, 'write'):
        wc.to_image().save(output_path, format='PNG')
        return output_path
    out_dir = os.path.dirname(output_path)
    if out_dir and not os.path.exists(out_dir):
        os.makedirs(out_dir)
    wc.to_file(output_path)
    return output_path


def make_cloud(titles, show=True):
    """命令行入口：分词统计 + 生成词云图 +（可选）弹窗显示。"""
    word_counts = analyze(titles)

    print("📊 新闻高频词 TOP 10（议程设置雏形）：")
    for word, count in word_counts.most_common(10):
        print(f"   {word}: {count} 次")

    path = generate_wordcloud(word_counts)
    print(f"✅ 词云图片已保存到：{path}")

    if show:
        import matplotlib.pyplot as plt
        plt.imshow(plt.imread(path))
        plt.axis('off')
        plt.show()
