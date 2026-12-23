import secrets
import string
from getpass import getpass


# 1. Evaluar la seguridad de una contraseña
def check_password(password):
    checks = {
        "Longitud mínima de 16 caracteres": len(password) >= 16,
        "Contiene mayúsculas": any(c.isupper() for c in password),
        "Contiene minúsculas": any(c.islower() for c in password),
        "Contiene números": any(c.isdigit() for c in password),
        "Contiene símbolos": any(c in string.punctuation for c in password)
    }

    return checks


# 2. Mostrar el nivel de seguridad
def security_level(score):
    if score == 5:
        return "ALTA"
    elif score >= 3:
        return "MEDIA"
    else:
        return "BAJA"


# 3. Generar una contraseña segura
def generate_password(length=24):
    if length < 16:
        raise ValueError("La longitud mínima es de 16 caracteres.")

    # Garantizar los cinco criterios
    password = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    for _ in range(length - len(password)):
        password.append(secrets.choice(characters))

    # Mezclar usando aleatoriedad criptográfica
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


# 4. Evaluar y recomendar mejoras
def evaluate_password():
    print("\n=== EVALUACIÓN DE CONTRASEÑAS ===")

    password = getpass("Introduce tu contraseña: ")

    checks = check_password(password)
    score = sum(checks.values())

    print("\nRESULTADOS")
    print("-" * 40)

    for criterion, passed in checks.items():
        status = "OK" if passed else "PENDIENTE"
        print(f"{criterion}: {status}")

    print(f"\nPuntuación: {score}/5")
    print(f"Nivel estimado: {security_level(score)}")

    if score < 5:
        print("\nRECOMENDACIONES")

        for criterion, passed in checks.items():
            if not passed:
                print(f"- Mejorar: {criterion}")

    print(
        "\nNota: esta puntuación comprueba requisitos básicos, "
        "pero no garantiza que una contraseña sea segura."
    )


# 5. Generar varias contraseñas
def generate_multiple():
    print("\n=== GENERADOR DE CONTRASEÑAS ===")

    try:
        length = int(input("Longitud (mínimo 16): "))
        quantity = int(input("Cantidad de contraseñas (1-20): "))

        if length < 16 or length > 128:
            print("La longitud debe estar entre 16 y 128.")
            return

        if quantity < 1 or quantity > 20:
            print("La cantidad debe estar entre 1 y 20.")
            return

        print("\nCONTRASEÑAS GENERADAS")
        print("-" * 40)

        for i in range(quantity):
            password = generate_password(length)
            print(f"{i + 1}. {password}")

    except ValueError:
        print("Error: introduce números válidos.")


# 6. Menú interactivo
def main():
    while True:
        print("\n" + "=" * 45)
        print("       PASSWORD SECURITY TOOLKIT")
        print("=" * 45)

        print("1. Evaluar una contraseña")
        print("2. Generar contraseñas seguras")
        print("3. Información de seguridad")
        print("4. Salir")

        option = input("\nSelecciona una opción: ").strip()

        if option == "1":
            evaluate_password()

        elif option == "2":
            generate_multiple()

        elif option == "3":
            print("\nCONSEJOS DE SEGURIDAD")
            print("- Utiliza contraseñas largas y únicas.")
            print("- Evita información personal.")
            print("- No reutilices contraseñas.")
            print("- Utiliza un gestor de contraseñas.")
            print("- Activa la autenticación multifactor.")

        elif option == "4":
            print("\nGracias por utilizar Password Security Toolkit.")
            break

        else:
            print("Opción no válida. Inténtalo nuevamente.")


if __name__ == "__main__":
    main()