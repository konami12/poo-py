from .Account import Account

class PayRollAccount(Account):
	__commission = -1000

	def __init__(self, user, balance):
		super().__init__(user, balance, "Cuenta de nomina")

	def withdrawal(self, mount):
		msg = "Cantidad no valida"
		if (mount > 0):
			new_balance = self.get_balance() - mount
			if (new_balance >= self.__commission):
				self.set_balance(new_balance)
				msg = f"Se realizao el retiro por ${mount:.2f}\n{self.__str__()}"
		return msg


	def deposit(self, mount):
		msg = "Cantidad no valida"
		if (mount > 0):
			new_balance = self.get_balance() + mount
			self.set_balance(new_balance)
			msg = f"El deposito por ${mount:.2f} fue realizado\n{self.__str__()}"
		return msg
