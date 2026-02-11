class ReporteEmisiones:

    def __init__(self, nombreEmpresa, consumoEnergia, consumoCombustible, factorEnergia, factorCombustible):
        self.__nombreEmpresa = nombreEmpresa
        self.__consumoEnergia = consumoEnergia
        self.__consumoCombustible = consumoCombustible
        self.__factorEnergia = factorEnergia
        self.__factorCombustible = factorCombustible


    def calcularEmisionesEnergia(self):
        return self.__consumoEnergia * self.__factorEnergia

    def calcularEmisionesCombustible(self):
        return self.__consumoCombustible * self.__factorCombustible

    def calcularEmisionesTotales(self):
        return self.calcularEmisionesEnergia() + self.calcularEmisionesCombustible()

    def clasificarEmpresa(self):
        total = self.calcularEmisionesTotales()

        if total < 10:
            return "Baja emisión"
        elif 10 <= total <= 50:
            return "Media emisión"
        else:
            return "Alta emisión"

    def mostrarReporte(self):
        print("\n----- REPORTE DE EMISIONES -----")
        print("Empresa:", self.__nombreEmpresa)
        print("Emisiones Energía:", self.calcularEmisionesEnergia())
        print("Emisiones Combustible:", self.calcularEmisionesCombustible())
        print("Emisiones Totales:", self.calcularEmisionesTotales())
        print("Clasificación:", self.clasificarEmpresa())

    def get_nombreEmpresa(self):
        return self.__nombreEmpresa

    def set_nombreEmpresa(self, nombreEmpresa):
        self.__nombreEmpresa = nombreEmpresa


empresa = input("Digite nombre de la empresa: ")
energia = float(input("Consumo de energía (kWh): "))
combustible = float(input("Consumo de combustible (litros): "))
factorE = float(input("Factor de energía: "))
factorC = float(input("Factor de combustible: "))

reporte1 = ReporteEmisiones(empresa, energia, combustible, factorE, factorC)

reporte1.mostrarReporte()