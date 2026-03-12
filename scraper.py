import requests
from bs4 import BeautifulSoup
import pandas as pd
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

data = []
for page_num in range(1, 51):
    url = base_url.format(page_num)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    books = soup.find_all('article', class_='product_pod')
    
    for book in books:
        title = book.find('h3').find('a')['title']
        price = book.find('p', class_='price_color').get_text()
        rating = book.find('p', class_='star-rating')['class'][1]
        
        data.append({
            'Title': title,
            'Price': price,
            'Rating': rating
        })
    
    print(f"Scraped page {page_num}...")

df = pd.DataFrame(data)
df.to_csv('all_books.csv', index=False)

print(f"Done! Total books scraped: {len(df)}")