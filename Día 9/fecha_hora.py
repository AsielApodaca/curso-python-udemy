from datetime import datetime, date

# mi_hora = datetime.time(17, 35, 50, 1500)
#
# print(mi_hora)

# mi_dia = datetime.date(2025, 10, 17)
#
#
# print(mi_dia.year)
# print(mi_dia.ctime())
# print(mi_dia.today())
#
# mi_fecha = datetime(2025, 5, 15, 22, 10, 15, 2500)
# mi_fecha = mi_fecha.replace(month = 11)
# print(mi_fecha)

# nacimiento = date(1993, 3, 5)
# defuncion = date(2095, 6, 19)
#
# vida = defuncion - nacimiento
#
# print(vida.days)

despierta = datetime(2022, 10, 5, 7, 30)
duerme = datetime(2022, 10, 5, 23, 45)

weaky = duerme - despierta
print(weaky)

