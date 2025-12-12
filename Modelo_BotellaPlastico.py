from Modelo_Botella import Botella

class BotellaPlastica(Botella): 
    def __init__(self, material, capacidad, forma, diseño, tapa, grabado):
        super().__init__(material, capacidad, forma, diseño, tapa, grabado)
    
    def contenerliquidos(self):
        print("el envase puede contener liquidos frios o e temperatura ambiente")
        
    def FacilitarVertido(self):
        print("los liquidos frios son faciles de verter en la botella")
        
    def CierreHermetico(self):
        print("El envase posee un cierre hermetico que no deja escapar ningun componente de la bebida")
    
    def Trasporte(self):
        print("El envase se puede transportar facilmente ya que el plastico es mas resistentes a posibles golpes")
        
    def Manejo(self):
        print("El envase es facil y praactico de manejar debido a su resistencia")
    
    def Compatibilidad(self):
        print("es muy compatible con bebidas frias y muy poco compatible con bebidas calientes")
    
    def Reutilizacion(self):
        print("Al ser de plastico se puede reulizar")
    
    def Trasparencia(self):
        print("es trasparante")