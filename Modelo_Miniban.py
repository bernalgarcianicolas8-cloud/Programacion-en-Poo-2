from Modelo_Vehiculo import Vehiculo

class Miniban(Vehiculo):
    def Funcionamiento(self):
        super().PedirDatos()
        super().ImprimirDatos()
        super().Climatizacion()
        super().TipodeSeguridad()
        super().SistemaDireccion()