from Modelo_BotellaPlastico import BotellaPlastica
from Modelo_BotellaVidrio import BotellaVidrio
from Base_Datos import Base_de_Datos
obj_base = Base_de_Datos()
while True:
    print("1.Agregar Botella Platico")
    print("2.Agregar Botella Vidrio")
    print("3.Combinar Botellas")
    print("4.Insertar Datos en las Botellas")
    print("5.Eliminar Dato en las Botellas")
    print("6.Buscar en que posicion esta el dato")
    print("7.Contar Numero de veces que se repite un dato")
    print("8.Ordenar Lista de Botellas")
    print("9.Invertir el orden de las Botellas")
    print("10.Salir")
    opcion = int(input("Seleccione una opcion: "))
    match opcion:
        case 1:
            obj_Botellaplastico = BotellaPlastica("Plastico", "500ml", "Cilindrica", "Moderno", "Rosca", "Ninguno")
            print(obj_Botellaplastico)
            obj_base.Agregar_Botella_Plastico(obj_Botellaplastico)
            print(obj_Botellaplastico.ImprimirDatos())
            print("Botella de plastico agregada.")
        case 2:
            obj_Botellavidrio = BotellaVidrio("Vidrio", "750ml", "Cilindrica", "Clasico", "Corcho", "Grabado Floral")
            print(obj_Botellavidrio)
            obj_base.Agregar_Botella_Vidrio(obj_Botellavidrio)
            print(obj_Botellavidrio.ImprimirDatos())
            print("Botella de vidrio agregada.")
        case 3:
            obj_base.CombinarLista()
            print("Botellas combinadas.")
        case 4:
            obj_base.InsertarDato()
        case 5:
            obj_base.EliminarDato()
        case 6:
            obj_base.buscarDato()
        case 7:
            obj_base.contarDato()
        case 8:
            obj_base.ordenarLista()
        case 9:
            obj_base.invertirLista()
        case 10:
            print("Saliendo del programa.")
            break   


