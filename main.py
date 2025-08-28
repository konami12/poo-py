from random import *
from data_base import users
from bank import *


accounts = []
for user in users:
	saving = SavingAccount(user["name"], user["balance"])
	pay_roll = PayRollAccount(user["name"], user["balance"])
	bussiness = BusinessAccount(user["name"], user["balance"])
	accounts.append(saving)
	accounts.append(pay_roll)
	accounts.append(bussiness)

for account in accounts:
	cash = account.get_balance()
	deposit = (randint(100, int(cash)))/100
	withdrawal = (randint(100, int(cash)))*2

	try:
		print(account.deposit(deposit))
		print(account.withdrawal(deposit))

	except InsufficientFundsError as Error:
		print(Error)
