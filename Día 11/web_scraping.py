import bs4
import requests
#
# resultado = requests.get('https://escueladirecta-blog.blogspot.com/')
#
# sopa = bs4.BeautifulSoup(resultado.text, 'lxml')
#
# widget_colapsable = sopa.select('.widget.BlogArchive')
# print(widget_colapsable)

resultado = requests.get('https://www.escueladirecta.com/l/products?sortKey=name&sortDirection=asc&page=1')

sopa = bs4.BeautifulSoup(resultado.text, 'lxml')

imagenes = sopa.select('img.ProductImage.object-cover')[0]['src']
print(imagenes)

imagen_curso_1 = requests.get(imagenes)

f = open('mi_imagen.jpg', 'wb')
f.write(imagen_curso_1.content)
f.close()