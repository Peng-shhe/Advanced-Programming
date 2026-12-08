import requests
import os

from lxml import html

url = r'https://books.toscrape.com/catalogue/page-1.html'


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
    cover_url = url + '/' + cover_url_relavant
    
    book_name = book_elem.xpath(r'.//h3/a')[0].get('title')

    price = book_elem.xpath(r'.//p[@class ="price_color"]/text()')[0]
    price = float(price.replace('Â£',''))
    
    book_detail_url = book_elem.xpath(r'.//h3/a')[0].get('href')
    book_detail_url = url + book_detail_url

    response_cover = requests.get(cover_url)
    cover_filename = book_name + '.jpg'
    cover_file = open(cover_filename,'wb')

    print('title:%s'%(book_name))
    print('price:%s'%(price))
    print('cover_url:%s'%(cover_url))
    print('book_detail_url:%s'%(book_detail_url))

    pass

print()