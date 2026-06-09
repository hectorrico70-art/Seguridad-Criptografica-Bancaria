# ============================================
# PROYECTO: SEGURIDAD CRIPTOGRÁFICA BANCARIA
# Autor: Hector Rico
# Lenguaje: Python
# ============================================

import hashlib
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet

# =========================================================
# FUNCION 1: HASH SHA-256
# =========================================================

def generar_hash():
    print("\n==============================")
    print(" GENERADOR HASH SHA-256")
    print("==============================")

    mensaje = input("Ingrese el mensaje: ")

    hash_sha256 = hashlib.sha256(mensaje.encode()).hexdigest()

    print("\nHASH GENERADO:")
    print(hash_sha256)

    print("\nExplicación:")
    print("- El mensaje fue convertido en un hash único.")
    print("- Si el mensaje cambia, el hash también cambia.")
    print("- Garantiza integridad de la información.")


# =========================================================
# FUNCION 2: FIRMA DIGITAL RSA
# =========================================================

def firma_digital():
    print("\n==============================")
    print(" FIRMA DIGITAL RSA")
    print("==============================")

    mensaje = input("Ingrese el mensaje a firmar: ").encode()

    print("\nGenerando claves RSA...")

    # Generar clave privada
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    # Generar clave pública
    public_key = private_key.public_key()

    print("Claves generadas correctamente.")

    # Firmar mensaje
    firma = private_key.sign(
        mensaje,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    print("\nFirma digital generada correctamente.")
    print("\nFirma:")
    print(firma.hex())

    # Verificación
    try:
        public_key.verify(
            firma,
            mensaje,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        print("\nVERIFICACIÓN EXITOSA")
        print("La firma es auténtica.")

    except Exception as e:
        print("\nERROR DE VERIFICACIÓN")
        print(str(e))

    print("\nExplicación:")
    print("- La clave privada firma el mensaje.")
    print("- La clave pública verifica autenticidad.")
    print("- Garantiza integridad y no repudio.")


# =========================================================
# FUNCION 3: CIFRADO AES-256
# =========================================================

def cifrado_aes():
    print("\n==============================")
    print(" CIFRADO AES-256")
    print("==============================")

    mensaje = input("Ingrese el mensaje confidencial: ").encode()

    print("\nGenerando clave AES...")

    # Generar clave
    clave = Fernet.generate_key()

    # Crear objeto cifrador
    cipher = Fernet(clave)

    # Cifrar
    texto_cifrado = cipher.encrypt(mensaje)

    print("\nTEXTO CIFRADO:")
    print(texto_cifrado.decode())

    # Descifrar
    texto_descifrado = cipher.decrypt(texto_cifrado)

    print("\nTEXTO DESCIFRADO:")
    print(texto_descifrado.decode())

    print("\nCLAVE AES:")
    print(clave.decode())

    print("\nExplicación:")
    print("- AES protege información sensible.")
    print("- Solo quien posee la clave puede descifrar.")
    print("- Utilizado en banca y sistemas financieros.")


# =========================================================
# MENU PRINCIPAL
# =========================================================

def menu():
    while True:

        print("\n====================================")
        print(" SISTEMA DE SEGURIDAD CRIPTOGRÁFICA ")
        print("====================================")

        print("1. Generar HASH SHA-256")
        print("2. Firma Digital RSA")
        print("3. Cifrado AES-256")
        print("4. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            generar_hash()

        elif opcion == "2":
            firma_digital()

        elif opcion == "3":
            cifrado_aes()

        elif opcion == "4":
            print("\nSaliendo del sistema...")
            break

        else:
            print("\nOpción inválida")


# =========================================================
# INICIO DEL PROGRAMA
# =========================================================

if __name__ == "__main__":
    menu()
