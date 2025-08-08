"""
Crear un código que le permita a un usuario realizar operaciones en su cuenta bancaria
1. Crear una clase llamada Persona la cual tendrá 2 atributos: nombre y apellido
2. Crear segunda clase llamada Cliente que heredará de persona. Adicional, tendrá atributos propios como
numero de cuenta, y balance (saldo)
Cliente tendrá 3 métodos: uno para imprimir a nuestro cliente (cuando se pida imprimir al cleinte muestr todos sus datos)
2 metodo = Depositar que permita decidir cuanto dinero quiere agregar a su cuenta
3 métodos = retirar que permita decidir cuanto dinero quiere sacar
3. Codigo para pedirle al usuario que elija lo que quiere hacer:Depositar o retirar
El usuario puede hacer tantas operaciones como quiera hasta que decida salir del programa
4. El programa debe ir llevando la cuenta de cuanto dinero hay en el balance y procurar que no pueda retirar más de lo que tiene en saldo
5. RECOMENDACION: Crear 2 funciones
1. Crear cliente y devolviendo a traves de return un objeto cliente ya creado
2. Inicio = funcion que organiza todo el codigo (primero llama a funcion crear cliente y luego tener al usuario en un loop
de si quiere retirar o depositar)
"""


class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente(Persona):
    def __init__(self, nombre, apellido, numero_cuenta, balance_saldo):
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance_saldo = balance_saldo


    def imprimir_cliente(self):
        print("Los datos del usuario son:")
        print(f"Nombre: {self.nombre}\nApellido: {self.apellido}\nNumero de cuenta: {self.numero_cuenta}\nSaldo: {self.balance_saldo}")

    def depositar(self):
        monto = int(input("¿Cuánto dinero quiere agregar a su cuenta?: "))
        self.balance_saldo += monto
        print(f"Has depositado {monto}. El nuevo saldo de la cuenta es {self.balance_saldo}")

    def retirar(self):
        retiro = int(input("¿Cuánto desea retirar?: "))
        if retiro > self.balance_saldo:
            print("Transacción rechazada. No hay saldo sufiiente")
            return
        self.balance_saldo -= retiro
        print(f"Retiraste un valor de {retiro}. Tu nuevo saldo es {self.balance_saldo}")

def crear_cliente():
    datos_cliente = Cliente("Adriana Lucia", "Villa", "23456789", 200.000)
    return  datos_cliente
cliente1 = crear_cliente()
cliente1.imprimir_cliente()

while True:
    def inicio():
        crear_cliente()
    print("¿Qué quieres hacer hoy? \n 1. Depositar \n 2. Retirar \n 3. Salir")
    opcion = input("Elige una opción (número): ")
    if opcion == "1":
        cliente1.depositar()
    elif opcion == "2":
        cliente1.retirar()
    elif opcion == "3":
        print("Gracias por utilizar nuestros servicios")
        exit()
    else:
        print("Error")









