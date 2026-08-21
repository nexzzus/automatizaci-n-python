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

            # Conseguir enlace del autor
            enlace_autor = cita.find("a")["href"]
            url_autor = "https://quotes.toscrape.com/" + enlace_autor

            print(url_autor)

            # Visitar página de cada autor
            respuesta_autor = requests.get(url_autor)
            html = respuesta_autor.text
            status_autor = respuesta_autor.status_code
            if status_autor != 200:
                print("No se pudo acceder al recurso")
            else:
                soup_autor = BeautifulSoup(html, "html.parser")
                fecha_nacimiento = soup_autor.find("span", class_="author-born-date").get_text()
                lugar_nacimiento = soup_autor.find("span", class_="author-born-location").get_text()

                fichero.write(f"{texto}\n--- {autor} -- {fecha_nacimiento} -- {lugar_nacimiento}\n\n")