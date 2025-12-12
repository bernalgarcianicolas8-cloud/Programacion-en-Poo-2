class Botella:
    def __init__(self, material, capacidad, forma, diseño, tapa, grabado):
        self.material = material
        self.capacidad = capacidad
        self.forma = forma
        self.diseño = diseño
        self.tapa = tapa
        self.grabados = grabado
    
    def ImprimirDatos(self):
        print(f"material: {self.material} ")
        print(f"capacidad: {self.capacidad} ")
        print(f"forma: {self.forma} ")
        print(f"diseño: {self.diseño} ")
        print(f"tapa: {self.tapa} ")
        print(f"Grabados: {self.grabados} ")
        print(" ")