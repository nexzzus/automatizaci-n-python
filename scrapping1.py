import requests
from bs4 import BeautifulSoup
import os

# url = "https://quotes.toscrape.com/"
base_url = "https://quotes.toscrape.com/page/"

os.makedirs("data/salida/scrapping", exist_ok=True)
with open("data/salida/scrapping/citas.txt", "w", encoding="utf-8") as fichero:
    for pagina in range(1, 6):
        url = base_url + str(pagina) + "/"

        respuesta = requests.get(url)
        html = respuesta.text

        soup = BeautifulSoup(html, "html.parser")

        citas = soup.find_all("div", class_="quote")

        # print(len(citas))

        for cita in citas:
            texto = cita.find("span", class_="text").get_text()
            autor = cita.find("small", class_="author").get_text()
            fichero.write(f"{texto}\n--- {autor}\n\n")