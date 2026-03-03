from figuras.fig import Figura
import math
class Circulo(Figura):
    def __init__(self):
        super().__init__()
        self.radio = ""
    def leerDatosCirculo(self):
        self.radio = float(input("Radio:"))
    def calcularArea1(self):
        self.Areacirculo = math.pi*(self.radio**2)
        
    def mostrarDatosCirculo(self):
        print(self.Areacirculo)