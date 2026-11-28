"""Módulo de consulta de registros del sensor BME680 (Tarea 3)."""


REGISTROS_BME680 = {
    "0x70": {
        "nombre": "CTRL_GAS_0",
        "funcion": "Control de funciones relacionadas con el sensor de gas.",
    },
    "0x71": {
        "nombre": "CTRL_GAS_1",
        "funcion": "Habilita la medición de gas y configura el calentador.",
    },
    "0x72": {
        "nombre": "CTRL_HUM",
        "funcion": "Configura el sobremuestreo de humedad.",
    },
    "0x74": {
        "nombre": "CTRL_MEAS",
        "funcion": (
            "Configura el sobremuestreo de temperatura y presión "
            "y el modo de operación."
        ),
    },
    "0x75": {
        "nombre": "CONFIG",
        "funcion": "Configura el filtro IIR y otros parámetros de medición.",
    },
    "0xD0": {
        "nombre": "ID",
        "funcion": "Identifica el chip. El valor esperado es 0x61.",
    },
    "0xE0": {
        "nombre": "RESET",
        "funcion": "Permite reiniciar el sensor escribiendo el valor 0xB6.",
    },
    "0x73": {
        "nombre": "MEAS_STATUS_0",
        "funcion": "Indica el estado de la medición y del calentador.",
    },
    "0x1D": {
        "nombre": "EAS_STATUS_0",
        "funcion": "Registro de estado según el documento de trabajo.",
    },
}


def ejecutar_consulta_bme680():
    """Permite consultar los registros por dirección o por nombre."""
    nombres_registros = {
        datos.get("nombre", "").upper(): direccion
        for direccion, datos in REGISTROS_BME680.items()
    }
    max_intentos = 3

    print("\n--- CONSULTA DE REGISTROS DEL SENSOR BME680 ---")
    print("Puede consultar por dirección o por nombre.")
    print("Ejemplos: 0x74 o CTRL_MEAS")
    print(f"Tiene {max_intentos} intentos disponibles.\n")

    for intento in range(1, max_intentos + 1):
        consulta = input(
            f"Intento {intento}/{max_intentos} - Consulta: "
        ).strip()

        if consulta.lower().startswith("0x"):
            consulta = "0x" + consulta[2:].upper()
        else:
            consulta = consulta.upper()

        direccion = (
            consulta
            if consulta in REGISTROS_BME680
            else nombres_registros.get(consulta)
        )
        datos = REGISTROS_BME680.get(direccion) if direccion else None

        if datos is not None:
            print("\nCONSULTA EXITOSA")
            print("-" * 30)
            print(f"Dirección: {direccion}")
            print(f"Nombre: {datos.get('nombre', 'No disponible')}")
            print(f"Función: {datos.get('funcion', 'No disponible')}")
            print("\nConsulta finalizada correctamente.")
            break

        print("Error controlado: dirección o nombre no encontrado.\n")
    else:
        print("Se agotaron los tres intentos permitidos.")
        print("Finalizando la consulta.")
