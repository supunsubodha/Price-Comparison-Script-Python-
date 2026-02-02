import requests
import json
import sys
import re
from bs4 import BeautifulSoup

user_agent = {'User-agent': 'Mozilla/5.0'}


def compare_prices(product_laughs, product_glomark):

    # url="https://scrape-sm1.github.io/site1/COCONUT%20market1super.html"
    url = product_laughs
    resp = requests.get(url, headers=user_agent)
    if resp.status_code != 200:
        raise Exception(f"Failed to fetch Laughs page, HTTP {resp.status_code}")
    page = resp.content

    soup = BeautifulSoup(page, "html.parser")
    # Laugh coconut price
    span = soup.find('span', class_='regular-price')
    if not span:
        raise Exception('Laughs price element not found')
    price_text = span.text.strip()
    m = re.search(r"[0-9]+(?:[.,][0-9]+)?", price_text)
    if not m:
        raise Exception('Could not parse Laughs price text')
    price_laughs = float(m.group(0).replace(',', ''))
    # Laugh coconut product name
    product_node = soup.find('div', class_='product-name')
    product_name_laughs = product_node.h1.text.strip() if product_node and product_node.h1 else 'Unknown'


    # url="https://glomark.lk/coconut/p/11624"
    url = product_glomark
    resp = requests.get(url, headers=user_agent)
    if resp.status_code != 200:
        raise Exception(f"Failed to fetch Glomark page, HTTP {resp.status_code}")
    page = resp.content
    soup = BeautifulSoup(page, "html.parser")
    # Glomark coconut price
    script_tag = soup.find('script', type="application/ld+json")
    if not script_tag:
        raise Exception('Glomark JSON-LD script not found')
    data = json.loads(script_tag.text.strip())
    offers = data.get('offers')
    if isinstance(offers, list) and offers:
        price_glomark = float(offers[0].get('price'))
    elif isinstance(data.get('offers'), dict) and data['offers'].get('price'):
        price_glomark = float(data['offers']['price'])
    else:
        raise Exception('Glomark price not found in JSON-LD')
    # Glomark coconut product name
    product_name_glomark = data.get('name', 'Unknown')



    print('Laughs  ', product_name_laughs, 'Rs.: ', price_laughs)
    print('Glomark ', product_name_glomark, 'Rs.: ', price_glomark)

    if (price_laughs > price_glomark):
        print('Glomark is cheaper Rs.:', price_laughs - price_glomark)
    elif (price_laughs < price_glomark):
        print('Laughs is cheaper Rs.:', price_glomark - price_laughs)
    else:
        print('Price is the same')


if __name__ == "__main__":
    try:
        compare_prices('https://scrape-sm1.github.io/site1/COCONUT%20market1super.html',
                       'https://glomark.lk/coconut/p/11624')
    except Exception as e:
        print('Error:', e)
