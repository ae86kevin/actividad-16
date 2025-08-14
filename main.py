class Biblioteca:
    def __init__(self,codigoU,titulo,autor,añoPublicion):
        self.codigoU = codigoU
        self.titulo = titulo
        self.autor = autor
        self.añoPublicacion=añoPublicion

    def mostrarInfo(self):
        print(f"Codigo: {self.codigoU}, titulo: {self.titulo}, autor: {self.autor}, año De publicaion: {self.añoPublicacion}")


class Usuario:
    def __init__(self,nombre,carnet,carrera):
        self.nombre = nombre
        self.carnet = carnet
        self.carrera = carrera

    def mostrarUsurio(self):
        print(f"Nombre: {self.nombre}, Carnet: {self.carnet}, Carrera: {self.carrera}")

class registrarlibro():
    def __init__(self):
        self.biblioteca = {}

    def agregarLibro(self):
        try:
            codigoU=int(input("Ingrese el codigo de la libro: "))
            if codigoU not in self.biblioteca:
                print("Codigo ya existente")
                return:

            titulo=input("Ingrese el titulo del libro: ")








class registarUsuario():
    def __init__(self):
        self.usuario = {}










