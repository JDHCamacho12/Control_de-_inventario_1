from utils import read_csv, load_config

def login():
    config = load_config()
    users_path = config["files"]["users"]
    max_attempts = config["login_attempts"]

    users = read_csv(users_path)

    if not users:
        print("No hay usuarios registrados en el sistema.")
        return False

    for attempt in range(1, max_attempts + 1):
        username = input("Ingresa el usuario: ")
        password = input("Ingresa la contraseña: ")

        for user in users:
            if user["username"] == username and user["password"] == password:
                print("\nInicio de sesión exitoso!\n")
                return True

        print(f"Usuario o contraseña inválidos. Intento {attempt} de {max_attempts}\n")

    print("Has alcanzado el número máximo de intentos.")
    return False

