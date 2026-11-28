"""Módulo de control del caudalímetro FMG71B (Tarea 2)."""


def ejecutar_control_caudal():
    """Ejecuta el control de caudal durante un máximo de 50 ciclos."""
    caudal = 15
    exceso_sostenido = 0
    interacciones_sostenidas = 5

    print("\n--- CONTROL DEL CAUDALÍMETRO FMG71B ---")

    for ciclo in range(50):
        print(f"\nCiclo {ciclo + 1} - Caudal actual: {caudal:.2f} L/min")

        if caudal > 25:
            exceso_sostenido += 1

            if exceso_sostenido >= interacciones_sostenidas:
                print("VALIDACIÓN: Lote descartado por turbulencia")
                break
        else:
            exceso_sostenido = 0

        if caudal < 12:
            print("Ajuste: Abriendo electroválvula de entrada")
            caudal += 1.5
        elif caudal <= 18:
            print("Ajuste: Caudal de destilación en zona óptima")
            caudal += 0.1
        else:
            print("Ajuste: Cerrando compuerta por exceso de flujo")
            caudal -= 2.0

    print("\nControl de caudal finalizado.")
