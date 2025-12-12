from Modelo_Botella import Botella

class BotellaVidrio(Botella): 
    def __init__(self, material, capacidad, forma, diseño, tapa, grabado):
        super().__init__(material, capacidad, forma, diseño, tapa, grabado)
    
    def contenerliquidos(self):
        print("el envase puede contener liquidos al clima")
        
    def FacilitarVertido(self):
        print("los liquidos frios son faciles de vertir")
        
    def CierreHermetico(self):
        print("El envase posee un cierre hermetico que no deja escapar ningun componente de la bebida")
    
    def Trasporte(self):
        print("El envase es complicado de transportar por su fragibilidad")
        
    def Manejo(self):
        print("El envase es un poco complicado de maneja debido a su fragilidad y su dureza")
    
    def Compatibilidad(self):
        print("es compatible con bebidas frias y compatible con bebidas calientes")
    
    def Reutilizacion(self):
        print("Si se reutiliza")
    
    def Trasparencia(self):
        print("es trasparante")