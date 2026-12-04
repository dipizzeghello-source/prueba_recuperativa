def calcularTotalPlan(plan, meses):
    if plan == "A":
        valorMensual = 40000
        valorMatricula = 0
    elif plan == "B":
        valorMensual = 32000
        valorMatricula = 10000
    else:
        valorMensual = 25000
        valorMatricula = 10000

    subtotal = valorMensual * meses

    if meses >= 6:
        if plan == "A" or plan == "B":
            porcentajeDescuento = 20
        else:
            porcentajeDescuento = 12
    elif meses >= 3:
        if plan == "A" or plan == "B":
            porcentajeDescuento = 10
        else:
            porcentajeDescuento = 5
    else:
        porcentajeDescuento = 0

    totalDescuento = subtotal * porcentajeDescuento // 100
    totalPagar = (subtotal - totalDescuento) + valorMatricula
    return totalPagar


def main():
    cantidadCotizaciones = 0
    while cantidadCotizaciones <= 0:
        try:
            cantidadCotizaciones = int(input("Ingrese cantidad de cotizaciones: "))
            if cantidadCotizaciones <= 0:
                print("¡Error! Ingrese un número entero positivo.")
        except ValueError:
            print("¡Error! Ingrese un número entero positivo.")

    contadorVip = 0
    contadorRegular = 0
    totalCotizado = 0

    for numeroCotizacion in range(1, cantidadCotizaciones + 1):
        print(f"--- Cotización {numeroCotizacion} ---")

        codigoValido = False
        while not codigoValido:
            codigoSocio = input("Ingrese código del socio: ")
            tieneEspacio = False
            tieneNumero = False

            for caracter in codigoSocio:
                if caracter == " ":
                    tieneEspacio = True
                if caracter.isdigit():
                    tieneNumero = True

            if len(codigoSocio) >= 6 and not tieneEspacio and tieneNumero:
                codigoValido = True
            else:
                print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

        planSocio = ""
        while planSocio not in ("A", "B", "C"):
            planSocio = input("Ingrese plan (A, B o C): ").upper()
            if planSocio not in ("A", "B", "C"):
                print("¡Plan inválido! Ingrese A, B o C.")

        mesesContratar = 0
        while not (1 <= mesesContratar <= 12):
            try:
                mesesContratar = int(input("Ingrese meses a contratar (1 a 12): "))
                if not (1 <= mesesContratar <= 12):
                    print("¡Error! Ingrese un número entero entre 1 y 12.")
            except ValueError:
                print("¡Error! Ingrese un número entero entre 1 y 12.")

        totalPagar = calcularTotalPlan(planSocio, mesesContratar)
        totalCotizado += totalPagar

        if totalPagar >= 150000:
            contadorVip += 1
            print(f"Total a pagar: ${totalPagar} - Socio VIP")
        else:
            contadorRegular += 1
            print(f"Total a pagar: ${totalPagar} - Socio Regular")

    print("=== RESUMEN DE COTIZACIONES ===")
    print(f"Socios VIP: {contadorVip}")
    print(f"Socios regulares: {contadorRegular}")
    print(f"Monto total cotizado: ${totalCotizado}")


if __name__ == "__main__":
    main()