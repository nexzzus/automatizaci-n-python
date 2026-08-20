import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

respuesta = requests.get(url)
html = respuesta.text

soup = BeautifulSoup(html, "html.parser")

citas = soup.find_all("div", class_="quote")

print(len(citas))