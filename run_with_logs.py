import sys
import os
import logging

# Включаем логирование
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

sys.path.insert(0, 'src')

print("=== ЗАПУСК ДЖАРВИСА ===")

try:
    from jarvis.main import main
    print(" Джарвис найден, запускаем...")
    main()
except Exception as e:
    print(f" Ошибка: {e}")
    import traceback
    traceback.print_exc()
