from .Account import Account

class SavingAccount(Account):
	__commission = .02

	def __init__(self, user, balance):
		super().__init__(user, balance, "Cuenta de Ahorro")

	def withdrawal(self, mount):
		msg = "Cantidad no valida"
		if (mount > 0):
			commission = mount + (mount* self.__commission)
			if (self.get_balance() > commission):
				new_balance = self.get_balance() - commission
				self.set_balance(new_balance)
				msg = f"El retiro por ${commission:.2f} fue realizado\n{self.__str__()}"
			else:
				msg = f"Fondos insuficientes para retirar ${mount:.2f} no se cubre la comision de ${(mount* self.__commission)}"
		return msg


	def deposit(self, mount):
		msg = "Cantidad no valida"
		if (mount > 0):
			new_balance = self.get_balance() + mount
			self.set_balance(new_balance)
			msg = f"El deposito por ${mount:.2f} fue realizado\n{self.__str__()}"
		return msg
