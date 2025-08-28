from .Account import Account
from .exceptions import InsufficientFundsError

class PayRollAccount(Account):
	__commission = -1000
	__type_account = "Cuenta de nomina"

	def __init__(self, user, balance):
		super().__init__(user, balance, self.__type_account)

	def withdrawal(self, mount):
		if (mount <= 0):
			raise InsufficientFundsError(f"Cantidad no valida ${mount} el monto no puede ser 0 o menor a 0")

		new_balance = self.get_balance() - mount
		if (new_balance < self.__commission):
			raise InsufficientFundsError(f"No cuentas con el saldo suficiente para retirar ${mount:.2f}")

		self.set_balance(new_balance)
		return f"Se realizao el retiro por ${mount:.2f}\n{self.__str__()}"

	def deposit(self, mount):
		if (mount <= 0):
			raise InsufficientFundsError(f"Cantidad no valida ${mount} el monto no puede ser 0 o menor a 0")
		new_balance = self.get_balance() + mount
		self.set_balance(new_balance)
		return f"El deposito por ${mount:.2f} fue realizado\n{self.__str__()}"
