from argon2 import PasswordHasher
import getpass

# =========================
# CONFIGURACIÓN DE SEGURIDAD
# =========================

# PEPPER (secreto del servidor - NO se guarda en BD)
PEPPER = "TrustworthyBank_SECRET_2026"

# Configuración Argon2 (seguridad bancaria)
ph = PasswordHasher(
    time_cost=3,        # número de iteraciones
    memory_cost=65536,  # uso de memoria (64MB)
    parallelism=2       # hilos de ejecución
)

# =========================
# FUNCIONES DEL SISTEMA
# =========================

def registrar_usuario():
    print("\n=== REGISTRO DE USUARIO ===")
    
    usuario = input("Ingrese nombre de usuario: ")
    password = getpass.getpass("Ingrese contraseña: ")

    # SALT automático + PEPPER manual
    password_segura = password + PEPPER

    hash_password = ph.hash(password_segura)

    # Simulación de base de datos (archivo local)
    with open("database.txt", "a") as db:
        db.write(f"{usuario}:{hash_password}\n")

    print("\n✔ Usuario registrado correctamente\n")


def iniciar_sesion():
    print("\n=== INICIO DE SESIÓN ===")

    usuario = input("Usuario: ")
    password = getpass.getpass("Contraseña: ")

    try:
        with open("database.txt", "r") as db:
            users = db.readlines()

        for line in users:
            user_db, hash_db = line.strip().split(":")

            if user_db == usuario:
                # Verificación con pepper
                password_segura = password + PEPPER

                if ph.verify(hash_db, password_segura):
                    print("\n✔ ACCESO CONCEDIDO\n")
                    return
                else:
                    print("\n✘ Contraseña incorrecta\n")
                    return

        print("\n✘ Usuario no encontrado\n")

    except FileNotFoundError:
        print("\n✘ No hay usuarios registrados aún\n")


def menu():
    while True:
        print("\n==============================")
        print(" TRUSTWORTHY BANK SYSTEM")
        print("==============================")
        print("1. Registrar usuario")
        print("2. Iniciar sesión")
        print("3. Salir")

        opcion = input("\nSeleccione opción: ")

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            iniciar_sesion()
        elif opcion == "3":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida")


# =========================
# EJECUCIÓN PRINCIPAL
# =========================

if __name__ == "__main__":
    menu()

