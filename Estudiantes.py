class Estudiante:

    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre 
        self.edad = edad
        self.carrera = carrera


    def presentarse(self):
        print("Hola, mi nombre es", self.nombre)
        print("Tengo", self.edad, "años")
        print("Estudio", self.carrera)


    def estudiar(self):
        print(self.nombre, "esta estudiando para sus clases.")

estudiante1 = Estudiante("Maria", 18, "Ingeniería en Tecnologías de la Información")
estudiante2 = Estudiante("Doménica", 19, "Economía")

print("INFORMACIÓN DEL PRIMER ESTUDIANTE")
estudiante1.presentarse()
estudiante1.estudiar()

print("----------------------------------------------------------")

print("INFORMACIÓN DEL SEGUNDO ESTUDIANTE")
estudiante2.presentarse()
estudiante2.estudiar()


