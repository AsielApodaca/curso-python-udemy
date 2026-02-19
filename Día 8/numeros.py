def generador_turno(area):
    turno = 0
    while True:
        turno += 1
        ticket = f"{area}-{turno}"
        yield ticket

def mostrar_siguiente_turno(generador):
    print(f'''Su turno es
    {next(generador)}
    aguarde y será atendido    
    ''')
