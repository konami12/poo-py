from .Account import Account
from .exceptions import InsufficientFundsError

class SavingAccount(Account):
	__commission = .02
	__type_account = "Cuenta de Ahorro"

	def __init__(self, user, balance):
		super().__init__(user, balance, self.__type_account)

	def withdrawal(self, mount):
		if (mount <= 0):
			raise InsufficientFundsError(f"Cantidad no valida ${mount} el monto no puede ser 0 o menor a 0")

		if (self.get_balance() < mount):
			raise InsufficientFundsError(f"No cuentas con el saldo suficiente para retirar ${mount:.2f}")

		commission = mount + (mount* self.__commission)
		if (self.get_balance() < commission):
			raise InsufficientFundsError(f"Fondos insuficientes para retirar ${mount:.2f} no se cubre la comision del ${(mount* self.__commission)}")

		new_balance = self.get_balance() - commission
		self.set_balance(new_balance)

		return f"El retiro por ${commission:.2f} fue realizado\n{self.__str__()}"

	def deposit(self, mount):
		if (mount <= 0):
			raise InsufficientFundsError(f"Cantidad no valida ${mount} el monto no puede ser 0 o menor a 0")
		new_balance = self.get_balance() + mount
		self.set_balance(new_balance)
		return f"El deposito por ${mount:.2f} fue realizado\n{self.__str__()}"
