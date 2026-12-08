# -*- coding: utf-8 -*-
"""爬取 Steam 商店首页各游戏的名称、原价与折扣价

参考 Main_save_html.py：requests + lxml 解析，结果打印并保存 CSV。
首页条目结构：a.tab_row_item（带 data-ds-appid，同一游戏可能出现在多个
标签页中，按 appid 去重）
  名称    → .tab_item_title
  原价    → .discount_original_price（仅折扣游戏有）
  折扣价  → .discount_final_price
无折扣游戏：原价 = 现价，折扣价留空；免费/未发售等无价格条目标记 N/A。
"""
import requests, os, csv, time
from lxml import html
import urllib3

url = 'https://store.steampowered.com/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                         'AppleWebKit/537.36 (KHTML, like Gecko) '
                         'Chrome/120.0 Safari/537.36'}


def fetch(url, retries=3):
    """带重试与指数退避的抓取。

    - 连接超时/连接错误：等待 1s、2s、4s… 后重试（应对 Steam 间歇性连接问题）
    - SSL 证书校验失败：常见于加速器/代理中间人解密，降级为不校验证书
      （仅课程练习用途，生产代码不要关闭证书校验）
    """
    verify = True
    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(url, headers=headers, timeout=30, verify=verify)
            resp.raise_for_status()
            return resp
        except requests.exceptions.SSLError:
            if not verify:
                raise
            print('SSL 证书校验失败（可能为加速器/代理中间人），改为不校验证书重试')
            verify = False
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        except (requests.exceptions.ConnectTimeout, requests.exceptions.ConnectionError) as e:
            if attempt == retries:
                raise
            wait = 2 ** (attempt - 1)
            print('第 %d 次连接失败（%s），%d 秒后重试…' % (attempt, type(e).__name__, wait))
            time.sleep(wait)


response = fetch(url)
page_elem = html.fromstring(response.text)

game_elems = page_elem.xpath('.//a[contains(@class, "tab_row_item")]')

games = []
seen_appids = set()
for game_elem in game_elems:
    appid = game_elem.get('data-ds-appid')
    if appid in seen_appids:        # 同一游戏在多个标签页重复出现，只保留首次
        continue
    seen_appids.add(appid)

    name = game_elem.xpath('.//*[contains(@class, "tab_item_title")]')[0].text.strip()

    original_elems = game_elem.xpath('.//*[contains(@class, "discount_original_price")]')
    final_elems = game_elem.xpath('.//*[contains(@class, "discount_final_price")]')
    original_price = original_elems[0].text.strip() if original_elems else ''
    discount_price = final_elems[0].text.strip() if final_elems else ''
    if not original_price:
        original_price = discount_price   # 无折扣：原价即现价
        discount_price = ''               # 折扣价留空表示无折扣

    games.append((name, original_price, discount_price))

    print('Name: %s' % (name))
    print('Original: %s' % (original_price or 'N/A'))
    print('Discount: %s' % (discount_price if discount_price else '(no discount)'))
    print()

# 结果保存为 CSV（脚本所在目录，utf-8-sig 便于 Excel 直接打开）
csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'steam_games.csv')
with open(csv_path, 'w', newline='', encoding='utf-8-sig') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(['name', 'original_price', 'discount_price'])
    writer.writerows(games)

print('共 %d 款游戏，结果已保存：%s' % (len(games), csv_path))
