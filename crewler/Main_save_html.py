import requests, os
from lxml import html

url = r'http://books.toscrape.com/catalogue/page-1.html'

# 输出目录：crewler\html（按脚本所在位置定位，与运行时的当前目录无关）
output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'html')
os.makedirs(output_dir, exist_ok=True)

response = requests.get(url)
src_code = response.text
page_elem = html.fromstring(src_code)

xpath = r'.//strong'
strong_elems = page_elem.xpath(xpath)
n_books = int(strong_elems[0].text)

book_elems = page_elem.xpath(r'.//article')
for book_elem in book_elems:
    img_elems = book_elem.xpath(r'.//img')
    cover_url_relavant = img_elems[0].get('src')
    cover_url = os.path.dirname(url) + \
        '/' + cover_url_relavant
    
    book_name = book_elem.xpath(r'.//h3/a')[0].get('title')

    # 书名可能含 Windows 文件名非法字符（\/:*?"<>|），替换后再用作文件名，
    # 否则含冒号的书名会被写入 NTFS 备用数据流，文件"看似没保存"
    safe_name = ''.join('_' if c in '\\/:*?"<>|' else c for c in book_name).strip().rstrip('.')
    
    price = book_elem.xpath(r'.//p[@class = "price_color"]')[0].text
    price = float(price.replace('Â£', ''))
    
    book_details_url = book_elem.xpath('.//div[@class = "image_container"]/a')[0].get('href')
    book_details_url = os.path.dirname(url) + \
        '/' + book_details_url
        
    print('Title: %s' % (book_name))
    print('Price: %0.2f' % (price))
    print('Cover: %s' % (cover_url))
    print('URL: %s' % (book_details_url))
    
    
    response_cover = requests.get(cover_url)

    cover_filename = safe_name + '.jpg'
    cover_file = open(os.path.join(output_dir, cover_filename), 'wb')
    cover_file.write(response_cover.content)
    cover_file.close()

    # 保存书籍详情页的 HTML 到硬盘
    response_details = requests.get(book_details_url)

    html_filename = safe_name + '.html'
    html_file = open(os.path.join(output_dir, html_filename), 'wb')
    html_file.write(response_details.content)
    html_file.close()

    print('HTML saved: %s' % (html_filename))
    print()
    
    

print()