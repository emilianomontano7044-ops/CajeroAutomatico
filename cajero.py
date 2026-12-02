# Saldo inicial del cajero
saldo = 100


print("Bienvenido al cajero automático")
print("Su saldo actual es: $", saldo)

# Muestra las opciones del menu
def menu():
    print("------- CAJERO AUTOMATICO -------")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Salir")

# Muestra el saldo disponible
def consultar_saldo():
    print("Su saldo actual es: $", saldo)

 # Funcion para retirar dinero   
def retirar_dinero():
    # Permite modificar el saldo original
    global saldo
    cantidad = int(input("cuanto quieres retirar: $"))

    # Evita retirar cero o cantidades negativas
    if cantidad <= 0:
        print("cantidad invalida")

     # Comprueba si hay suficiente saldo    
    elif cantidad > saldo:
        print("saldo insuficiente")
    else:
        # Resta la cantidad al saldo
        saldo = saldo - cantidad
        print("retiro exitoso. Su nuevo saldo es: $", saldo)

# Funcion para depositar dinero
def depositar_dinero():
    # Permite modificar el saldo original
    global saldo
    cantidad = int(input("cuanto quieres depositar: $"))

    # Comprueba que el deposito sea positivo
    if cantidad <= 0:
        print("cantidad invalida")
    else:
         # Suma la cantidad al saldo
        saldo = saldo + cantidad
        print("deposito exitoso. Su nuevo saldo es: $", saldo)
        
# Repite el menu hasta que el usuario decida salir
while True:
     menu()
     opcion = input("Seleccione una opción: ")

     # Ejecuta la opcion seleccionada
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
 