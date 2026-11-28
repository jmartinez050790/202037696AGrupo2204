# ESCENARIO 4: Copie exactamente este bloque para auditar
caudal = 15 
exceso_sostenido = 0
interacciones_sostenidas = 5

for ciclo in range(50):

    if caudal > 25:
        exceso_sostenido += 1

        if exceso_sostenido >= interacciones_sostenidas:

         print("VALIDACIÓN: Lote descartado por turbulencia")
        break

    else:
        exceso_sostenido =0

    if caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5

    elif caudal >= 12 and caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1

    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0