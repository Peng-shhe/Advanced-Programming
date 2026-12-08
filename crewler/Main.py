import requests, os
from lxml import html

url = r'http://books.toscrape.com/catalogue/page-1.html'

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

    cover_filename = book_name + '.jpg'
    cover_file = open(cover_filename, 'wb')
    cover_file.write(response_cover.content)
    cover_file.close()


    print()
    
    

print()