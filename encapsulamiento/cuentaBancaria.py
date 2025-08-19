class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self._saldo = saldo
        self.__pin = "1234"

    def depositar(self, monto):
        self._monto += monto

    def mostrarSaldo(self):
        return f"Saldo: {self._saldo}"


c1 = CuentaBancaria("Juan", 1000)
print(c1.mostrarSaldo())
