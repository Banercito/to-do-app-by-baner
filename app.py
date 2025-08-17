from database import init_db
from models import Task

def menu():
    print("\n--- GESTIÓN DE TAREAS ---")
    print("1. Agregar tarea")
    print("2. Ver todas las tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")

def main():
    init_db()
    while True:
        menu()
        choice = input("Selecciona una opción: ")

        if choice == "1":
            title = input("Título de la tarea: ")
            desc = input("Descripción: ")
            Task.create(title, desc)
            print("✅ Tarea creada.")

        elif choice == "2":
            tasks = Task.all()
            print("\n--- LISTA DE TAREAS ---")
            for t in tasks:
                status = "✔️" if t.done else "❌"
                print(f"{t.id}. {t.title} - {t.description} [{status}]")

        elif choice == "3":
            task_id = int(input("ID de la tarea a marcar: "))
            Task.update(task_id, 1)
            print("✅2 Tarea completada.")

        elif choice == "4":
            task_id = int(input("ID de la tarea a eliminar: "))
            Task.delete(task_id)
            print("🗑️ Tarea eliminada.")

        elif choice == "5":
            print("👋 Saliendo...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
