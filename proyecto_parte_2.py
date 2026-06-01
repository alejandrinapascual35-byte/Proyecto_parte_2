#La voutique se llama "MUNDO BELLO"
usuarios={}
inventario= 90  #esmaltes 
producto= "esmaltes"
contraseña_correcta="Boutique1928"
while True:
    codigo=input("Ingrese el codigo de acceso: ").strip()
    if codigo==contraseña_correcta:
        print("Acceso condicedo.!Bienvenido a MUNDO BELLO")
        break
    else:
        print("el codigo es incorrecto. Intente de nuevo...")
while True:
    print("n\ ____MENU PRINCIPAL___")
    print("1. Registrarse")
    print("2. Iniciar sesion")
    print("3. Salir")

    opcion=input("Elige una opcion: ")
    if opcion == "1":
        usuario = input ("Ingrese un usuario: ").strip()
        if usuario in usuarios :
            print("Ese usuario ya existe. Intente de nuevo..")
        else:
            contraseña=input("Ingrese una contraseña: ")
            usuarios[usuario]=contraseña
            print("Usuario registrado")

            print("n\ ____MENU PRINCIPAL____")
            print("1. Registrar venta")
            print("2. Ver inventario")
            print("3. Salir")

            op=input("Elige una opcion: ")
            if op== "1":
                cantidad=int(input("Ingresa la cantidad vendida: "))
                if cantidad < 0 :
                    print("No debes vender la cantidad negativa ")
                elif cantidad > inventario :
                    print("No hay suficiente inventario. Inventario actual: ",inventario,producto)
                else:
                    inventario-=cantidad #resta la venta al inventario
                    print("Venta registrada. Nuevo inventario: ", inventario,producto)
            elif op=="2" :
                print("Inventario actual: ",inventario)
            elif op=="3" :
                print("Saliendo del sisitema...")
                break
    elif opcion=="2":
        usuario=input("Usuario: ")
        contraseña=input("Contraseña: ")

        if usuario in usuarios and usuarios[usuario]==contraseña :
            print(f"Inicio sesion exitosamente.¡Bienvenido a MUNDO BELLO..!")
            while True:
                print("n\ ____MENU PRINCIPAL____")
                print("1. Registrar venta")
                print("2. Ver inventario")
                print("3. Salir")
                opc=input("elige una opcion: ")
                if op== "1":
                    cantidad=int(input("Ingresa la cantidad vendida: "))
                    if cantidad < 0 :
                        print("No debes vender la cantidad negativa ")
                    elif cantidad > inventario :
                        print("No hay suficiente inventario. Inventario actual: ",inventario)
                    else:
                        inventario-=cantidad #resta la venta al inventario
                        print("Venta registrada. Nuevo inventario: ", inventario)
                elif op=="2" :
                    print("Inventario actual: ",inventario,producto)
                elif op=="3" :
                    print("Saliendo del sisitema...")
                break

        else:
            print("Usuario o contraseña incorrecta. Intenta de nuevo")

    elif opcion=="3" :
        print("Saliendo del sistema...")
        break