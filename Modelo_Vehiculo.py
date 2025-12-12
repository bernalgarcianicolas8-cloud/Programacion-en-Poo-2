class Vehiculo:
    def __init__(self):
        self.modelo = ""
        self.color = ""
        self.motor = ""
        self.NdePuertas = 0
        self.CapacidadPasajeros = 0
        self.TipoCombustible = ""
        self.TipoSeguridad = ""
    
    def PedirDatos(self):
        self.modelo = input("ingrese el Modelo del Vehiculo")
        self.color = input("Cual es el color del vehiculo?: ")
        self.motor = input("Que tipo de motor Utiliza el vehiculo?: ")
        self.NdePuertas = input("Cuantas puertas tiene el vehiculo?: ")
        self.CapacidadPasajeros = input("Cual es la Capacidad de pasajeros?: ")
        self.TipoCombustible = input("Que tipo de combustible utiliza: ")
        self.TipoSeguridad = input("Que tipo de seguridad tiene su vehiculo?")
        
    def ImprimirDatos(self):
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Motor: {self.motor}")
        print(f"Numero de Puertas: {self.NdePuertas}")
        print(f"Capacidad de Pasajeros: {self.CapacidadPasajeros}")
        print(f"Tipo de Combustible: {self.TipoCombustible}")
        
    def Arranque(self):
        print(f"Enciende el motor del vehiculo {self.modelo}")
    
    def Apagado(self):
        print(f"Detiene completamente el motor del vehiculo {self.modelo}")
        
    def Aceleracion(self):
        print("Controla la velocidad del Vehiculo")
    
    def SistemaDireccion(self):
        print("Permite girar y orientar el vehiculo")
    
    def Climatizacion(self):
        print("Regula la temperatura interna")
    
    def TipodeSeguridad(self):
        print(f"Seguridad del vehiculo: {self.TipoSeguridad}")
    
    def Luces(self):
        print("Ilumina el camino y mejora la vista")
    
    def SistemaVentana(self):
        print("Sube o Baja los vidrios del auto")
        
    def SistemadeEspejo(self):
        print("Ajuste los espejos para mejor visibilidad")