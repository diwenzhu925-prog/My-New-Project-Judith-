"""标题级单标签分类。各类独立匹配，保留证据供人工复核。"""
import re
import unicodedata

RULES = {
    "时政与国际": "外交 外长 元首 总统 习近平 特朗普 习主席 北约 联合国 乌克兰 俄乌 政要 峰会 两会 国务院 领导人 大选 停火 制裁 使馆 央媒 G20",
    "经济与金融": "经济 金融 经贸 出口 进口 贸易 股市 银行 证券 基金 人民币 物价 投资 财报 房价 买卖房 楼市 利率 央行 消费 市值 上市公司 营收 股票 关税 新能源车",
    "科技与科学": "科技 智能技术 人工智能 芯片 机器人 大模型 航天 卫星 火箭 航天器 无人机 量子 科研 算法 基因 灭绝 计算机 软件 AI GPT ChatGPT",
    "社会与民生": "民生 外卖 教育 高考 学校 校园 养老 养老金 就业 工资 月薪 社保 铁路 高铁 交通 电力供应 医疗 医院 医保 药企 健康 疫苗 宝宝 遗嘱 诈骗 警方 消防 事故 辟谣 动物园 住房 还债 失业 交通事故 取空",
    "文化与娱乐": "文化 文物 遗址 博物馆 非遗 电影 影片 奥斯卡 电视剧 综艺 出道 晚会 演唱会 音乐 乐队 歌手 动画 小说 复联 票房 导演 影帝 舞台 纪录片 影视 演员",
    "体育竞技": "体育 足球 篮球 乒乓球 羽毛球 网球 跳水 游泳 马拉松 奥运 世界杯 全运会 欧冠 国足 NBA CBA",
    "游戏与网络文化": "游戏 电竞 手游 玩家 实机 二次元 短视频 直播间 网络热梗 原神 绝区零 宝可梦 王者荣耀 英雄联盟 赛博朋克",
    "气象与环境": "气象 天气 暴雨 暴雪 降雨 大雪 这场雪 台风 洪水 寒潮 高温 气温 气候 地震 山火 环保 生态 污染 降雪 预警信号",
}
REVIEW = "待复核"
OTHER = "其他"
TOPICS = [*RULES, REVIEW, OTHER]


def pattern(words):
    # 同一类别优先匹配长词，避免把“养老金”再算一次“养老”。
    terms = [rf"(?<![a-z]){word}(?![a-z])" if word.isascii() else re.escape(word)
             for word in sorted(words.split(), key=len, reverse=True)]
    return re.compile("|".join(terms), re.I)


PATTERNS = {name: pattern(words) for name, words in RULES.items()}


def classify(title):
    text = unicodedata.normalize("NFKC", title)
    # 平台活动标签不参与主题计分，原文保留供复核。
    text = re.sub(r"【AI全民制作人】", "", text, flags=re.I)
    hits = {}
    for name, regex in PATTERNS.items():
        words = list(dict.fromkeys(w.upper() for w in regex.findall(text)))
        if words:
            hits[name] = words
    high = max(map(len, hits.values()), default=0)
    leaders = [name for name, words in hits.items() if len(words) == high]
    topic = OTHER if not leaders else leaders[0] if len(leaders) == 1 else REVIEW
    if "人民币" in text and ("是谁" in text or "人物" in text) and topic == "经济与金融":
        topic = REVIEW
    return {"topic": topic, "matches": hits}
