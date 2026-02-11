class Pedido:

    def __init__(self, cliente, valorPedido, costoEnvio, distanciaKm):
        self.__cliente = cliente
        self.__valorPedido = valorPedido
        self.__costoEnvio = costoEnvio
        self.__distanciaKm = distanciaKm


    def aplicarDescuento(self):

        if self.__valorPedido > 100.000:
            descuento = self.__valorPedido * 0.10
            self.__valorPedido -= descuento

    def ajustarEnvioPorDistancia(self):
        
        if self.__distanciaKm > 10:
            self.__costoEnvio += 5000  

    def calcularTotal(self):
        return self.__valorPedido + self.__costoEnvio

    def mostrarFactura(self):
        print("factura")
        print("cliente:", self.__cliente)
        print("valor del pedido:", self.__valorPedido)
        print("costo de envío:", self.__costoEnvio)
        print("total a pagar:", self.calcularTotal())


    def get_cliente(self):
        return self.__cliente

    def set_cliente(self, cliente):
        self.__cliente = cliente

cliente = input("digite nombre del cliente: ")
valor = float(input("digite valor del pedido: "))
envio = float(input("digite costo de envio: "))
distancia = float(input("digite distancia en Km: "))

pedido1 = Pedido(cliente, valor, envio, distancia)

pedido1.aplicarDescuento()
pedido1.ajustarEnvioPorDistancia()

pedido1.mostrarFactura()