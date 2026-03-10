from entidades.envio_terrestre import EnvioTerrestre

et = EnvioTerrestre("Juanito",
                     "Calle 1 Punta Arena,Guaymas Sonora",
                     150.6,
                     1004,
                     1000)


total = et.calcular_costo()
print(total)
