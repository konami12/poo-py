from abc import ABC, abstractmethod

class Account(ABC):
	def __init__(self, user, balance, type):
		self._user = user
		self._type = type
		self.__balance = float(balance)

	def __str__(self):
		return f"Hola {self._user.title()} tu saldo es de : ${self.__balance:.2f} en tu cuenta de {self._type}\n"

	@abstractmethod
	def withdrawal(self, amount):
		pass

	@abstractmethod
	def deposit(self, amount):
		pass

	def get_balance(self):
		return float(self.__balance)

	def set_balance(self, balance):
		self.__balance = float(balance)

