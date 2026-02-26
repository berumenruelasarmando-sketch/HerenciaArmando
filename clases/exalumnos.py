from clases.alumnos import Alumnos
from clases.profesores import Profesor


class Exalumno(Alumnos,Profesor):
    def __init__(self):
        super().__init__()
        self.titulo = ""
    
    def leerDatosExalumno(self):
        self.titulo = input("Titulo: ")
        
    def mostrarDatosExalumnos(self):
        print(self.titulo)