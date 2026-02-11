class UsuarioStreaming:
    
    def __init__(self, nombre, plan):
        self.__nombre = nombre           
        self.__plan = plan
        self.__horasVistas = 0
        self.__peliculasVistas = 0



    def verContenido(self, horas):
        self.__horasVistas += horas
        self.__peliculasVistas += 1

    def calcularCostoMensual(self):
        if self.__plan.lower() == "basico":
            return 19.900
        elif self.__plan.lower() == "estandar":
            return 29.900
        elif self.__plan.lower() == "premium":
            return 39.900
        else:
            return 0

    def tipoUsuario(self):
        if self.__horasVistas > 40:
            return "usuario frecuente"
        else:
            return "usuario casual"

    def mostrarResumen(self):
        print("resumen del usuario")
        print("nombre:", self.__nombre)
        print("plan:", self.__plan)
        print("horas vistas:", self.__horasVistas)
        print("peliculas vistas:", self.__peliculasVistas)
        print("Costo mensual:", self.calcularCostoMensual())
        print("clasificacion:", self.tipoUsuario())

  
    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_plan(self):
        return self.__plan

    def set_plan(self, plan):
        self.__plan = plan



nombre = input("digite su nombre: ")
plan = input("digite su plan (basico, estandar, premium): ")

usuario1 = UsuarioStreaming(nombre, plan)


horas = float(input("¿cuantas horas vio este mes? "))
usuario1.verContenido(horas)

usuario1.mostrarResumen()