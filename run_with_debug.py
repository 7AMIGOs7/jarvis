import sys
import os
import logging

# Включаем максимальное логирование
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

sys.path.insert(0, 'src')

print("=== ЗАПУСК С ЛОГИРОВАНИЕМ ===")

try:
    import jarvis.daemon
    print(" Модуль загружен, запускаем main()...")
    jarvis.daemon.main()
except Exception as e:
    print(f" Фатальная ошибка: {e}")
    import traceback
    traceback.print_exc()
