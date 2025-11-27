import sys
sys.path.insert(0, 'src')

print("=== АНАЛИЗ ФУНКЦИИ main() В DAEMON ===")

from jarvis.daemon import main
import inspect

# Получаем исходный код main
source = inspect.getsource(main)
print("Код функции main():")
print(source)

# Проверяем, что она возвращает
print("Вызываем main()...")
result = main()
print(f"main() вернула: {result}")
