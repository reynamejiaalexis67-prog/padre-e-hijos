from entidades.envio import Envio

class EnvioAereo(Envio):
    
    def __init__(self, cliente:str, 
                 direccion:str,
                 peso:float,
                 distancia:float,
                 tarifa_aereopuerto:float,
                 tarifa_envio_aereo:float):
    
        super().__init__(cliente, direccion, peso, distancia)
        
        self.tarifa_aereopuerto=tarifa_aereopuerto
    
        self.tarifa_envio_aereo=tarifa_envio_aereo
        
    def calcular_costo_aereo(self):
        costo_base = self.calcular_costo_base()
        total = costo_base + self.tarifa_combustible
        return total 
        