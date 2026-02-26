from clases.alumnos import Alumnos
from clases.profesores import Profesor
from clases.exalumnos import Exalumno

def main():
    #al = Alumnos()
    #al.leerDatosPersona()
    #al.leerDatosAlumno()
    #al.mostrarDatosPersona()
    #al.mostrarDatosAlumnos()
    #prof = Profesor()
    #prof.leerDatosProfesor()
    #prof.mostrarDatosProfesor()
    
    exa = Exalumno()
    exa.leerDatosPersona()
    exa.leerDatosAlumno()
    exa.leerDatosProfesor()
    exa.leerDatosExalumno()
    print("*******************")
    exa.mostrarDatosPersona()
    exa.mostrarDatosAlumnos()
    exa.mostrarDatosProfesor()
    exa.mostrarDatosExalumnos()
    
if __name__ == "__main__":
    main()