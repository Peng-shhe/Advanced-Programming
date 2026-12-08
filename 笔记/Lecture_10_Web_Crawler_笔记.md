# Lecture 10 · Web Crawler 网络爬虫

> 课程：Advanced programming（Zibang Zhang, JNU）
> 课件：Lecture_10_Web_Crawler(1).pptx（共 6 页）

---

## 一、什么是网络爬虫（Web Crawler）

**crawler** [ˈkrɔ:lə(r)] 爬虫。

**定义**：自动浏览并抓取网页的程序。它向目标网站发送 HTTP 请求，取回 HTML 源码或 API 数据，提取所需信息（文本、链接、图片、价格等），并可进一步存储或分析。

**一句话公式**：

```
爬虫 = 自动发请求 + 解析内容 + 提取/保存数据
```

## 二、基本工作流程（Basic Workflow）

| 步骤 | 做什么 | 常用工具 |
| --- | --- | --- |
| 1. 种子 URL（Seed URLs） | 从一个或多个初始 URL 开始 | 手工给定 |
| 2. 发送请求（Send requests） | 抓取 HTML 或 API 返回的 JSON | `requests` |
| 3. 解析内容（Parse content） | 在源码中定位目标数据 | `BeautifulSoup4`、`lxml`、正则 |
| 4. 提取并存储（Extract and store） | 写入 CSV、数据库或文件 | `csv`、`pandas`、第 7 讲文件操作 |
| 5. 发现新链接（Discover new links） | 从页面抽出链接放入队列，**回到第 2 步循环**——这才是"爬" | 队列 + `set` 去重 |

要点：单次抓取只是"下载"，**第 5 步的链接发现与循环**才构成"爬虫"。

最小示例（quotes.toscrape.com 首页名言）：

```python
import requests
from bs4 import BeautifulSoup

resp = requests.get('https://quotes.toscrape.com/')   # ② 发请求
resp.raise_for_status()                                # 状态非 200 抛异常
soup = BeautifulSoup(resp.text, 'lxml')                # ③ 解析

for q in soup.select('.quote'):                        # ④ 提取
    text   = q.select_one('.text').get_text()
    author = q.select_one('.author').get_text()
    print(author, ':', text)

next_link = soup.select_one('.next a')                 # ⑤ 发现新链接
if next_link:
    next_url = 'https://quotes.toscrape.com' + next_link['href']
    print('下一页:', next_url)   # 放入队列继续循环即为翻页爬虫
```

## 三、合规注意事项（Compliance Notes）

爬虫本身是**中性技术**，使用时应遵守：

1. **尊重 `robots.txt`**：网站根目录下的爬虫协议（如 `https://example.com/robots.txt`），声明哪些路径允许/禁止抓取
2. **限制请求速率（Rate-limit）**：避免给服务器造成过大压力；可加 `time.sleep()`、控制并发
3. **不抓取个人隐私数据，不绕过登录/验证码进行未授权访问**
4. **遵守适用法律与网站服务条款（Terms of Service）**

记忆点：技术无罪，但"怎么爬、爬什么、爬多快"决定了是否合规。

## 四、可自由练习的网站（Test Sites）

以下网站**专门为爬虫练习设计**，场景丰富且无合规顾虑：

| 网站 | 特点 | 可练技能 |
| --- | --- | --- |
| **Toscrape** | 经典练习站：虚构书店 + 名言站 | 翻页、JavaScript 渲染内容、表格、登录页 https://toscrape.com|
| **Scrape This Site** | 从静态表格到动态内容的多种场景 | 翻页、AJAX 数据加载、伪造请求头、登录交互、CSRF token 处理 |
| **Spiderbuf** | **中文** Python 爬虫实战平台，渐进式关卡 | 从基础 requests/lxml 到 AJAX 动态加载、验证码登录、进阶反爬对抗，适合系统提升 |
| **Scraping Sandbox** | 无限滚动、数据表格、表单提交等场景；**故意限速**（如 10 秒 60 次） | 练习带**重试与退避（retry & backoff）**逻辑的健壮爬虫 |
| **Oxylabs Scraping Sandbox** | 模拟电商沙盒，3000+ 商品，JS 加载元素 | 现代电商站点的抓取挑战 |

选择建议：入门从 **Toscrape**（quotes + books）开始；想系统刷关用 **Spiderbuf**；练反爬与限速容错用 **Scraping Sandbox**。

---

## 五、与前面章节的衔接

- **第 7 讲 Files**：抓回的数据用 `open(..., 'w')` / `csv` 写入文件保存；`with` 管理文件句柄
- **第 8 讲 Exception Handling**：网络请求是高发异常场景——`requests` 超时、`ConnectionError`、解析 `KeyError`，务必 `try-except` + 重试；`finally` 释放资源
- **第 9 讲 Collection Types**：
  - URL 待抓队列 → `list` / `collections.deque`
  - 已抓 URL 去重 → **`set`**（O(1) 判存在，避免重复抓取）
  - 结构化结果（标题、价格、链接）→ **`dict`**，多条记录再装入 `list`，最终可写 JSON/CSV

```
种子URL → requests 抓取 → BS4/lxml 解析 → dict 存字段 → CSV/文件落盘
    ▲                                              │
    └──────── set 去重 + 队列管理新链接 ◄───────────┘
```
