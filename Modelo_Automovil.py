from Modelo_Vehiculo import Vehiculo

class Automovil(Vehiculo):
    def Funcionamiento(self):
        super().PedirDatos()
        super().ImprimirDatos()
        super().Arranque()
        super().Aceleracion()
        super().TipodeSeguridad()