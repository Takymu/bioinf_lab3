from clearml import Task

def run_hello_world():
    task = Task.init(project_name="Homework3", task_name="Hello World Pipeline")
    
    print("--- Шаг 1: Инициализация тестового пайплайна ---")
    print("Выполнение: Шаг 1 завершен успешно!")
    
    print("--- Шаг 2: Вывод приветственного сообщения ---")
    print("Hello World! Интеграция с ClearML работает корректно.")
    
    task.close()
    print("Тестовый пайплайн завершен.")

if __name__ == "__main__":
    run_hello_world()