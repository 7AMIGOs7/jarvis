import sys
sys.path.insert(0, 'src')

print("=== ПРОВЕРКА НАЛИЧИЯ ФУНКЦИИ MAIN ===")

try:
    from jarvis.daemon import main
    print(" main импортирована")
    print(f"Тип: {type(main)}")
    print(f"Callable: {callable(main)}")
    
    # Пробуем вызвать
    print("Пробуем вызвать...")
    result = main()
    print(f"Результат вызова: {result}")
    
except Exception as e:
    print(f" Ошибка: {e}")
    import traceback
    traceback.print_exc()

# Проверим что вообще есть в daemon
print("\n=== СОДЕРЖИМОЕ DAEMON ===")
import jarvis.daemon
for item in dir(jarvis.daemon):
    if not item.startswith('_'):
        print(f"{item}: {type(getattr(jarvis.daemon, item))}")
