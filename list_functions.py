import sys
sys.path.insert(0, 'src')

import jarvis.daemon
import inspect

print("=== ФУНКЦИИ В DAEMON ===")
for name in dir(jarvis.daemon):
    obj = getattr(jarvis.daemon, name)
    if callable(obj) and not name.startswith('_'):
        print(f"Функция: {name}")
        try:
            sig = inspect.signature(obj)
            print(f"  Сигнатура: {sig}")
        except:
            print(f"  Не удалось получить сигнатуру")
