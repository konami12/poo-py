from .Account import Account

class BussinessAccount(Account):
	__commission = 50

	def __init__(self, user, balance):
		super().__init__(user, balance, "Cuenta empresarial")

	def withdrawal(self, mount):
		msg = "Cantidad no valida"
		if (mount > 0 and mount < self.get_balance()):
			new_balance = self.get_balance() - mount
			self.set_balance(new_balance)
			msg = f"Se realizao el retiro por ${mount:.2f}\n{self.__str__()}"
		return msg


	def deposit(self, mount):
		msg = "Cantidad no valida"
		if (mount > 0):
			mount = mount - self.__commission
			if (mount > 0):
				new_balance = self.get_balance() + mount
				self.set_balance(new_balance)
				msg = f"El deposito por ${mount:.2f} fue realizado\n{self.__str__()}"
			else:
				msg = f"No se puede reaizar el deposito ya que es menor a la comision cobrada de ${self.__commission:.2f}"
		return msg

