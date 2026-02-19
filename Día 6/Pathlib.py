from pathlib import Path, PureWindowsPath

carpeta = Path('/Users/asielapodaca/Documents/Courses/Python Udemy/Python/Día 6/prueba.txt')

ruta_windows = PureWindowsPath(carpeta)
print(ruta_windows)

print(carpeta.read_text())
print(carpeta.name)
print(carpeta.suffix)
print(carpeta.stem)

if not carpeta.exists():
    print("Este archivo no existe")
else:
    print("Este archivo existe")