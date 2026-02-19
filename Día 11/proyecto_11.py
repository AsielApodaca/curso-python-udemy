import bs4
import requests

url_base = 'https://books.toscrape.com/catalogue/page-{}.html'

five_stars_books = []
contador_libros = 0

for n in range(1, 11):
    resultado = requests.get(url_base.format(n))
    soup = bs4.BeautifulSoup(resultado.text, 'lxml')
    libros = soup.select('article.product_pod')
    contador_libros += len(libros)

    for libro in libros:
        if libro.select_one('.Five'):
            titulo = libro.h3.a['title']
            five_stars_books.append(titulo)

print(f"Se encontraron {len(five_stars_books)} titulos de 5 estrellas "
      f"en una busqueda de {contador_libros} libros")
print(five_stars_books)