from pathlib import Path

base = Path.home()
guia = Path(base, "Barcelona", "Sagrada_Familia", Path("roblox","babft.txt"))
guia2 = guia.with_name("La_Pedrera.txt")
print(base)
print(guia)

print(guia.parent.parent)

print("Europa:")
europa = Path(Path.cwd(), "Europa")

for txt in Path(europa).glob("*.txt"):
    print(txt)

guia = Path("Europa","España","Barcelona","Sagrada_Familia.txt")
en_europa = guia.relative_to(Path("Europa"))
en_espania = guia.relative_to(Path("Europa","España"))
print(en_europa)
print(en_espania)