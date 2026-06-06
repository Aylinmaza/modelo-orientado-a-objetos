class Estudiantes:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Carrera: {self.carrera}")

    def estudiar(self, materia):
        print(f"{self.nombre} está estudiando {materia}")

estudiante1 = Estudiantes("Patricia", 19, "Educacion Inicial")
estudiante2 = Estudiantes("Carmen", 21, "Ingenieria en Sistemas")

estudiante1.mostrar_informacion()
estudiante1.estudiar("Matemáticas")

estudiante2.mostrar_informacion()
estudiante2.estudiar("Programación")
