
# Consulta segura de registros del sensor BME680
# Protocolo de comunicación: I2C

registros_bme680 = {
    "0x70": {
        "nombre": "CTRL_GAS_0",
        "funcion": "Control de funciones relacionadas con el sensor de gas."
    },
    "0x71": {
        "nombre": "CTRL_GAS_1",
        "funcion": "Habilita la medicion de gas y configura el calentador."
    },
    "0x72": {
        "nombre": "CTRL_HUM",
        "funcion": "Configura el sobremuestreo de humedad."
    },
    "0x74": {
        "nombre": "CTRL_MEAS",
        "funcion": "Configura el sobremuestreo de temperatura y presion y el modo de operacion."
    },
    "0x75": {
        "nombre": "CONFIG",
        "funcion": "Configura el filtro IIR y otros parametros de medicion."
    },
    "0xD0": {
        "nombre": "ID",
        "funcion": "Identifica el chip. El valor esperado es 0x61."
    },
    "0xE0": {
        "nombre": "RESET",
        "funcion": "Permite reiniciar el sensor escribiendo el valor 0xB6."
    },
    "0x73": {
        "nombre": "MEAS_STATUS_0",
        "funcion": "Indica el estado de la medicion y del calentador."
    },
    "0x1D": {
        "nombre": "EAS_STATUS_0",
        "funcion": "Registro de estado segun el documento de trabajo."
    }
}

# Crear un indice para consultar tambien por nombre
nombres_registros = {}

for direccion, datos in registros_bme680.items():
    nombre = datos.get("nombre", "").upper()
    nombres_registros[nombre] = direccion

# Limitar el numero de intentos
MAX_INTENTOS = 3

print("=" * 45)
print(" CONSULTA DE REGISTROS DEL SENSOR BME680")
print("=" * 45)
print("Puede consultar por direccion o por nombre.")
print("Ejemplos: 0x74 o CTRL_MEAS")
print(f"Tiene {MAX_INTENTOS} intentos disponibles.\n")

for intento in range(1, MAX_INTENTOS + 1):

    consulta = input(
        f"Intento {intento}/{MAX_INTENTOS} - Consulta: "
    ).strip()
    consulta = consulta.upper() if not consulta.lower().startswith("0x") else "0x" + consulta[2:].upper()

    # Buscar primero por direccion
    direccion = consulta if consulta in registros_bme680 else None

    # Si no se encontro, buscar por nombre
    if direccion is None:
        direccion = nombres_registros.get(consulta)

    # Obtener los datos de forma segura
    datos = registros_bme680.get(direccion) if direccion else None

    if datos is not None:
        print("\nCONSULTA EXITOSA")
        print("-" * 30)
        print(f"Direccion: {direccion}")
        print(f"Nombre: {datos.get('nombre', 'No disponible')}")
        print(f"Funcion: {datos.get('funcion', 'No disponible')}")
        print("\nConsulta finalizada correctamente.")
        break

    print("Error controlado: direccion o nombre no encontrado.\n")

else:
    print("Se agotaron los tres intentos permitidos.")
    print("Finalizando el programa.")

