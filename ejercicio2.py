def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar socios VIP")
    print("5. Mostrar socios")
    print("6. Salir")
    print("====================================")


def leerOpcion():
    opcion = 0
    while not (1 <= opcion <= 6):
        try:
            opcion = int(input("Ingrese una opción: "))
            if not (1 <= opcion <= 6):
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        except ValueError:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")
    return opcion


def validarCodigo(codigo):
    if len(codigo) < 6:
        return False

    tieneNumero = False
    for caracter in codigo:
        if caracter == " ":
            return False
        if caracter.isdigit():
            tieneNumero = True

    return tieneNumero


def validarNombre(nombre):
    return len(nombre.strip()) > 0


def validarPlan(plan):
    return plan.upper() in ("A", "B", "C")


def validarMeses(meses):
    return isinstance(meses, int) and not isinstance(meses, bool) and 1 <= meses <= 12


def calcularTotal(plan, meses):
    planNormalizado = plan.upper()

    if planNormalizado == "A":
        valorMensual = 40000
        matricula = 0
    elif planNormalizado == "B":
        valorMensual = 32000
        matricula = 10000
    else:
        valorMensual = 25000
        matricula = 10000

    subtotal = valorMensual * meses

    if meses >= 6:
        if planNormalizado == "A" or planNormalizado == "B":
            porcentajeDescuento = 20
        else:
            porcentajeDescuento = 12
    elif meses >= 3:
        if planNormalizado == "A" or planNormalizado == "B":
            porcentajeDescuento = 10
        else:
            porcentajeDescuento = 5
    else:
        porcentajeDescuento = 0

    descuento = subtotal * porcentajeDescuento // 100
    return (subtotal - descuento) + matricula


def buscarSocio(lista, codigo):
    codigoBuscado = codigo.lower()
    for indice in range(len(lista)):
        if lista[indice]["codigo"].lower() == codigoBuscado:
            return indice
    return -1


def registrarSocio(lista):
    codigo = ""
    while not validarCodigo(codigo):
        codigo = input("Ingrese código del socio: ")
        if not validarCodigo(codigo):
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    if buscarSocio(lista, codigo) != -1:
        print(f"El código '{codigo}' ya se encuentra registrado.")
        return

    nombre = ""
    while not validarNombre(nombre):
        nombre = input("Ingrese nombre del socio: ")
        if not validarNombre(nombre):
            print("¡Nombre inválido! No puede estar vacío.")

    plan = ""
    while not validarPlan(plan):
        plan = input("Ingrese plan (A, B o C): ")
        if not validarPlan(plan):
            print("¡Plan inválido! Ingrese A, B o C.")
    plan = plan.upper()

    meses = 0
    while not validarMeses(meses):
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if not validarMeses(meses):
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    total = calcularTotal(plan, meses)
    nuevoSocio = {
        "codigo": codigo,
        "nombre": nombre,
        "plan": plan,
        "meses": meses,
        "total": total,
        "vip": False
    }
    lista.append(nuevoSocio)
    print(f"Socio registrado con éxito. Total a pagar: ${total}")


def actualizarVip(lista):
    for socio in lista:
        if socio["total"] >= 150000:
            socio["vip"] = True
        else:
            socio["vip"] = False
    print("Estado VIP actualizado.")


def mostrarSocios(lista):
    actualizarVip(lista)
    if len(lista) == 0:
        print("No hay socios registrados.")
        return

    print("=== LISTA DE SOCIOS ===")
    for indice, socio in enumerate(lista):
        estadoTexto = "VIP" if socio["vip"] else "REGULAR"
        print(f"Código: {socio['codigo']}")
        print(f"Nombre: {socio['nombre']}")
        print(f"Plan: {socio['plan']}")
        print(f"Meses: {socio['meses']}")
        print(f"Total pagado: ${socio['total']}")
        print(f"Estado: {estadoTexto}")
        if indice < len(lista) - 1:
            print("*" * 40)


def main():
    listaSocios = []
    print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

    opcion = 0
    while opcion != 6:
        mostrarMenu()
        opcion = leerOpcion()

        if opcion == 1:
            registrarSocio(listaSocios)
        elif opcion == 2:
            codigoBuscar = input("Ingrese código a buscar: ")
            posicion = buscarSocio(listaSocios, codigoBuscar)
            if posicion != -1:
                socio = listaSocios[posicion]
                print(f"Socio encontrado en la posición {posicion}:")
                print(
                    f"Código: {socio['codigo']} | Nombre: {socio['nombre']} | "
                    f"Plan: {socio['plan']} | Meses: {socio['meses']} | Total: ${socio['total']}"
                )
            else:
                print(f"El socio con código '{codigoBuscar}' no se encuentra registrado.")
        elif opcion == 3:
            codigoEliminar = input("Ingrese código del socio a eliminar: ")
            posicion = buscarSocio(listaSocios, codigoEliminar)
            if posicion != -1:
                listaSocios.pop(posicion)
                print("Socio eliminado correctamente.")
            else:
                print(f"El socio con código '{codigoEliminar}' no se encuentra registrado.")
        elif opcion == 4:
            actualizarVip(listaSocios)
        elif opcion == 5:
            mostrarSocios(listaSocios)
        elif opcion == 6:
            print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")


if __name__ == "__main__":
    main()