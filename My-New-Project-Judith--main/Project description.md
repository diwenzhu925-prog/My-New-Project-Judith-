# Project Proposal: News Agenda-Setting Analysis via Word Cloud
# 项目计划书：基于词云的新闻议程设置分析

---

## 1. Project Title / 项目名称
**English:**  
An Empirical Study on Baidu News Hot Search Agenda-Setting Based on Python Word Cloud

**中文：**  
基于Python词云的百度新闻热搜议程设置实证研究

---

## 2. Background and Significance / 项目背景与意义
**English:**  
In the era of information explosion, online news hotlists serve as a direct reflection of media agenda-setting. According to McCombs and Shaw's agenda-setting theory, the media may not tell us what to think, but they are stunningly successful in telling us what to think about. This project uses web scraping and text mining to transform abstract communication theories into quantifiable visual data, helping us understand which topics are currently being highlighted by mainstream media.

**中文：**  
在信息爆炸的时代，网络新闻热搜榜是媒体议程设置能力的直接体现。根据麦库姆斯和肖的议程设置理论，媒体或许不能告诉我们“怎么想”，但却极为成功地告诉我们“想什么”。本项目利用爬虫与文本挖掘技术，将抽象的传播学理论转化为可量化的可视化数据，帮助理解当前主流媒体正在突出哪些议题。

---

## 3. Project Objectives / 项目目标
**English:**  
- Automatically fetch the top 15 hot news headlines from Baidu News homepage.  
- Perform Chinese word segmentation and remove meaningless stopwords (e.g., "的", "了", "是").  
- Generate a word cloud image that visually highlights the most frequent keywords.  
- Provide a brief communication analysis based on the generated word cloud.

**中文：**  
- 自动抓取百度新闻首页前15条热点标题。  
- 进行中文分词，并剔除“的、了、是”等无意义停用词。  
- 生成词云图，视觉化呈现高频关键词。  
- 根据词云结果，给出简短的传播学议题分析。

---

## 4. Technology Stack / 技术工具栈
**English:**  
| Module | Technology / Library | Purpose |
| :--- | :--- | :--- |
| Development Environment | VS Code + Python 3.14 | Code editing and execution |
| Web Request | `requests` | Fetch HTML from Baidu News |
| HTML Parsing | `beautifulsoup4` | Extract headlines from HTML |
| Chinese Segmentation | `jieba` | Split Chinese sentences into words |
| Visualization | `wordcloud` + `matplotlib` | Generate and display word cloud |

**中文：**  
| 模块 | 技术 / 库 | 作用 |
| :--- | :--- | :--- |
| 开发环境 | VS Code + Python 3.14 | 代码编写与运行 |
| 网络请求 | `requests` | 获取百度新闻页面HTML |
| 网页解析 | `beautifulsoup4` | 从HTML中提取标题 |
| 中文分词 | `jieba` | 将中文句子切分为独立词语 |
| 可视化 | `wordcloud` + `matplotlib` | 生成并展示词云图 |

---

## 5. Implementation Steps / 实施步骤
**English:**  
1. **Requirement Analysis** – Define the target website (Baidu News) and stopword list.  
2. **Coding** – Write `spider.py` (crawler) and `analysis.py` (word cloud generator).  
3. **Testing** – Run `main.py`, debug font path (to display Chinese correctly on macOS), generate `wordcloud.png`.  
4. **Analysis** – Observe the largest words in the cloud and write a short conclusion about the current media agenda.

**中文：**  
1. **需求分析** – 确定目标网站（百度新闻）及停用词表。  
2. **编码开发** – 编写 `spider.py`（爬虫）和 `analysis.py`（词云生成）。  
3. **测试运行** – 执行 `main.py`，调试字体路径（确保macOS正确显示中文），生成 `wordcloud.png`。  
4. **结果分析** – 观察词云图中最显著的词汇，撰写简短的媒体议程结论。

---

## 6. Expected Deliverables / 预期成果
**English:**  
- A high-definition word cloud image (`output/wordcloud.png`).  
- A terminal output displaying the top 10 high‑frequency keywords with their counts.  
- This bilingual project proposal (the current document).

**中文：**  
- 一张高清词云图（`output/wordcloud.png`）。 
![词云图示例](wordcloud.png) 
- 终端输出高频词TOP 10及其出现次数。  
- 本双语项目计划书（即当前文档）。

---

## 7. Challenges Encountered and Solutions / 问题与解决方案
**English:**  
- **Issue 1:** Pip in the virtual environment was broken (`No module named pip3`).  
  **Solution:** Deleted the old `.venv` folder and recreated it using `python3 -m venv .venv`, then reinstalled dependencies with the Tsinghua mirror.  
- **Issue 2:** Chinese characters displayed as boxes in the word cloud on macOS.  
  **Solution:** Specified the correct system font path `/System/Library/Fonts/PingFang.ttc` in the code.

**中文：**  
- **问题1：** 虚拟环境中的pip损坏（`No module named pip3`）。  
  **解决方案：** 删除旧`.venv`文件夹，用`python3 -m venv .venv`重建，并换用清华镜像源重装依赖。  
- **问题2：** macOS系统下词云中文显示为方框。  
  **解决方案：** 在代码中指定系统正确的中文字体路径 `/System/Library/Fonts/PingFang.ttc`。

---

## 8. References / 参考文献
**English:**  
1. McCombs, M. E., & Shaw, D. L. (1972). The agenda-setting function of mass media. *Public Opinion Quarterly*, 36(2), 176-187.  
2. McKinney, W. (2012). *Python for Data Analysis*. O'Reilly Media.

**中文：**  
1. 麦库姆斯，肖. (1972). 大众传媒的议程设置功能.《舆论季刊》，36(2)，176-187.  
2. McKinney, W. (2012). 《利用Python进行数据分析》. O'Reilly Media.