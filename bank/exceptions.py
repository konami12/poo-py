class InsufficientFundsError(Exception):
	def __init__(self, mensaje="No hay suficiente saldo para completar la operación."):
		self.mensaje = mensaje
		super().__init__(self.mensaje)
