import sys
import os
import logging

# Включаем подробное логирование
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

sys.path.insert(0, 'src')

print("=== ЗАПУСК ДЖАРВИСА ЧЕРЕЗ DAEMON ===")

try:
    from jarvis.daemon import main
    print(" Daemon найден, запускаем...")
    main()
except Exception as e:
    print(f" Ошибка: {e}")
    import traceback
    traceback.print_exc()
