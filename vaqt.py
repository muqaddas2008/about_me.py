sekund = int(input("Sekund kiriting: "))

soat = sekund // 3600
daqiqa = (sekund % 3600) // 60
qoldiq = sekund % 60

print(soat, "soat", daqiqa, "daqiqa", qoldiq, "sekund")