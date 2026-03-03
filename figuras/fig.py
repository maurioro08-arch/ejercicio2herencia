class Figura(object):
    def __init__(self):
        self.nombre = ""
        self.color = ""
    def leerDatosfigura(self):
        self.nombre = input("nombre:")
        self.nombre = input("nombre:")
    def mostrarDatosFiguras(self):
        print(self.color,self.nombre)