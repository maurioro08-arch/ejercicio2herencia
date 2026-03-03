from figuras.fig import Figura
from figuras.circulos import Circulo
from figuras.triangulos import Triangulo

def menuPrincipal():
    while True:
        print(" \n\n :: Menú principal :: ")
        print("1.- circulos")
        print("2.- triangulos")
        print("3.- Salir")
        
        op = int(input("Elija la opcion deseada"))
        print()
        match(op):
            
            case 1:
                cir = Circulo() 
                cir.leerDatosfigura
                cir.leerDatosCirculo() 
                cir.calcularArea1()
                cir.mostrarDatosCirculo() 
                cir.mostrarDatosFiguras()
            case 2:
                tri = Triangulo()
                tri.leerDatosfigura
                tri.leerDatosTriangulo()
                tri.calcularArea2()
                tri.mostrarDatosTriangulo()
                tri.mostrarDatosFiguras
            case 3:
                print("Hasta pronto")
                break
            case _:
                print("opcion no válida")
