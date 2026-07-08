import requests
from bs4 import BeautifulSoup
url = 'https://quotes.toscrape.com'

#Use requests to get method to fetch the data from the url

response = requests.get(url)
print(response.status_code)
soup = BeautifulSoup(response.content, 'html.parser')
quotes = soup.find_all('div', class_='quote')

for quote in quotes:
    text = quote.find('span', class_='text').get_text()
    author = quote.find('small', class_='author').get_text()
    print('Quote:', text)
    print('Author:', author)
    print('-' * 100)