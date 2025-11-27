import sys
sys.path.insert(0, 'src')
import logging

# Включаем логирование
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

print("=== РУЧНОЙ ЗАПУСК ДЖАРВИСА ===")

try:
    from jarvis.daemon import main
    print(" Джарвис загружен, запускаем...")
    main()
except Exception as e:
    print(f" Ошибка: {e}")
    import traceback
    traceback.print_exc()
