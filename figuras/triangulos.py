from figuras.fig import Figura

class Triangulo(Figura):
    def __init__(self):
        super().__init__()
        self.base = ""
        self.altura = ""
    def leerDatosTriangulo(self):
        self.base = float(input("base:"))
        self.altura = float(input("altura:"))
    def calcularArea2(self):
        self.Areatriangulo = (self.base*self.altura)/2
        
    def mostrarDatosTriangulo(self):
        print(self.Areatriangulo)