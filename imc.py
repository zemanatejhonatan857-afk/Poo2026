class Persona:
    def __init__(self, nombre, peso, altura):
        self.nombre = nombre
        self.peso = peso
        self.altura = altura

    def calcular_imc(self):
        imc = self.peso / (self.altura ** 2)
        return imc

    def clasificar_imc(self):
        imc = self.calcular_imc()

        if imc < 18.5:
            return "bajo peso"
        elif 18.5 <= imc < 24.9:
            return "peso normal"
        elif 25 <= imc < 29.9:
            return "sobrepeso"
        else:
            return "obesidad"

    def mostrar_resultado(self):
        imc = self.calcular_imc()
        clasificacion = self.clasificar_imc()

        print(f"nombre: {self.nombre}")
        print(f"IMC: {imc:.2f}")
        print(f"clasificación: {clasificacion}")



print("calcular imc")

nombre = input("ingrese su nombre: ")
peso = float(input("ingrese su peso en kg: "))
altura = float(input("ingrese su altura m : "))

persona1 = Persona(nombre, peso, altura)
persona1.mostrar_resultado()