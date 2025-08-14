class biblioteca:
    def __init__(self,codigoU,titulo,autor,añoPublicion):
        self.codigoU = codigoU
        self.titulo = titulo
        self.autor = autor
        self.añoPublicacion=añoPublicion

    def mostrarInfo(self):
        print(f"Codigo: {self.codigoU}, titulo: {self.titulo}, autor: {self.autor}, año De publicaion: {self.añoPublicacion}")


class usuario:
    def __init__(self,nombre,carnet,carrera):
        self.nombre = nombre
        self.carnet = carnet
        self.carrera = carrera

    def mostrarUsurio(self):
        print(f"Nombre: {self.nombre}, Carnet: {self.carnet}, Carrera: {self.carrera}")

class gestionar:
    def __init__(self):
        self.biblioteca = {}
        self.usuario={}






