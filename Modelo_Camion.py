from Modelo_Vehiculo import Vehiculo

class Camion(Vehiculo):
    def Funcionamiento(self):
        super().PedirDatos()
        super().ImprimirDatos()
        super().SistemaVentana()
        super().TipodeSeguridad()
        super().SistemadeEspejo()
        