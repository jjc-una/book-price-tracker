import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import date
import os

url = "https://books.toscrape.com/catalogue/page-1.html"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

books = soup.find_all('article', class_='product_pod')

data = []
today = str(date.today())

for book in books:
    title = book.find('h3').find('a')['title']
    price = book.find('p', class_='price_color').get_text()
    # Remove the £ sign and convert to a real number
    price_clean = float(price.replace('Â£', '').replace('£', ''))
    
    data.append({
        'Title': title,
        'Price': price_clean,
        'Date': today
    })

df_today = pd.DataFrame(data)

# Check if we have old data to compare against
if os.path.exists('price_history.csv'):
    df_old = pd.read_csv('price_history.csv')
    df_combined = pd.concat([df_old, df_today])
    
    # Find price drops
    print("\n🔍 Checking for price drops...\n")
    for title in df_today['Title']:
        old_prices = df_old[df_old['Title'] == title]['Price']
        new_price = df_today[df_today['Title'] == title]['Price'].values[0]
        
        if len(old_prices) > 0:
            old_price = old_prices.values[-1]
            if new_price < old_price:
                print(f"🔥 PRICE DROP: {title}")
                print(f"   Was: £{old_price} → Now: £{new_price}\n")
else:
    df_combined = df_today
    print("First run — no previous prices to compare yet.")

# Save everything
df_combined.to_csv('price_history.csv', index=False)
print(f"\n✅ Prices saved for {today}")