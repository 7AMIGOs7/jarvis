import sys
import os

# Добавляем src в путь
sys.path.insert(0, 'src')

print("=== ДЕБАГ ИНФОРМАЦИЯ ===")
print(f"Текущая папка: {os.getcwd()}")
print(f"Python path: {sys.path}")

try:
    # Пробуем импортировать
    from jarvis.main import main
    print(" Импорт jarvis.main успешен!")
    
    # Запускаем
    print(" Запускаем main()...")
    main()
    
except ImportError as e:
    print(f" Ошибка импорта: {e}")
    print("Проверяем структуру...")
    import os
    if os.path.exists('src/jarvis/main.py'):
        print(" Файл src/jarvis/main.py существует")
    else:
        print(" Файл src/jarvis/main.py не найден")
        
except Exception as e:
    print(f" Другая ошибка: {e}")
    import traceback
    traceback.print_exc()
