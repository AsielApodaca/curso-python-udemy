archivo = open('Prueba1.txt', 'a') #r,w,a
archivo.write('hola')
archivo.write('\nmundo')

archivo.writelines(['hola','mundo','aqui','estoy'])
archivo.close()