from users import login
from equipment import register_equipment, list_equipment, get_equipment_by_id

def menu():
    print("1) Registrar equipo")
    print("2) Listar equipos")
    print("3) Buscar equipo por ID")
    print("4) Salir")

def main():
    if not login():
        return
    while True:
        menu()
        option = input("Selecciona una opción: ").strip()
        if option == "1":
            register_equipment()
        elif option == "2":
            list_equipment()
        elif option == "3":
            get_equipment_by_id()
        elif option == "4":
            print("Salir del sistema")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()
