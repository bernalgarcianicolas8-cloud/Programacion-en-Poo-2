from Modelo_Automovil import Automovil
from Modelo_Miniban import Miniban
from Modelo_Camion import Camion

while True:
    print("Que vehiculo desea elegir?")
    print("1. Automovil")
    print("2. Miniban")
    print("3. Camion")
    print("4. Salir del menu")
    opcion = int(input("Ingrese la Opcion que desea Elegir (1-3): "))
    match opcion: 
        case 1: 
            obj_carro = Automovil()
            obj_carro.Funcionamiento()
        case 2: 
            Obj_Miniban = Miniban()
            Obj_Miniban.Funcionamiento()
        case 3: 
            Obj_Camion = Camion()
            Obj_Camion.Funcionamiento()
        case 4: 
            print("Saliendo del menu......")
            break