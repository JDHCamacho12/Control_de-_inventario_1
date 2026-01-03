from utils import read_csv, write_csv, load_config
from datetime import date

def register_equipment():
    config = load_config()
    path = config["files"]["equipment"]
    equipment_list = read_csv(path)
    equipment = {
        "equipment_id": input("Identificación del equipo: "),
        "name": input("Nombre del equipo: "),
        "category": input("Categoría: "),
        "status": config.get("default_equipment_status", "unknown"),
        "created_date": str(date.today()),
        "description": input("Descripción (opcional): ")
    }
    equipment_list.append(equipment)
    fields = equipment.keys()
    write_csv(path, equipment_list, fields)
    print("\n Equipo registrado exitosamente.\n")

def list_equipment():
    config = load_config()
    path = config["files"]["equipment"]
    equipment_list = read_csv(path)
    if not equipment_list:
        print("No hay equipos registrados.")
        return
    for e in equipment_list:
        print(f"{e['equipment_id']} | {e['name']} | {e['category']} | {e['status']}")

def get_equipment_by_id():
    config = load_config()
    path = config["files"]["equipment"]
    equipment_list = read_csv(path)
    search_id = input("Ingrese la identificación del equipo: ")
    for e in equipment_list:
        if e["equipment_id"] == search_id:
            for key, value in e.items():
                print(f"{key}: {value}")
            return
    print("Equipo no encontrado")