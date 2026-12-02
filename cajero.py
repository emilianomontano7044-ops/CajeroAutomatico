saldo = 100

print("Bienvenido al cajero automático")
print("Su saldo actual es: $", saldo)

def menu():
    print("------- CAJERO AUTOMATICO -------")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Salir")

def consultar_saldo():
    print("Su saldo actual es: $", saldo)
def retirar_dinero():
    global saldo
    cantidad = int(input("cuanto quieres retirar: $"))
    
    if cantidad <= 0:
        print("cantidad invalida")
    elif cantidad > saldo:
        print("saldo insuficiente")
    else:
        saldo = saldo - cantidad
        print("retiro exitoso. Su nuevo saldo es: $", saldo)

def depositar_dinero():
    global saldo
    cantidad = int(input("cuanto quieres depositar: $"))
    
    if cantidad <= 0:
        print("cantidad invalida")
    else:
        saldo = saldo + cantidad
        print("deposito exitoso. Su nuevo saldo es: $", saldo)

while True:
     menu()
     opcion = input("Seleccione una opción: ")

     if opcion == "1":
        consultar_saldo()
     elif opcion == "2":
        retirar_dinero()
     elif opcion == "3":
        depositar_dinero()
     elif opcion == "4":
        print("Gracias por usar el cajero automático.")
        break
     else:
        print("Opción no válida.")   
 