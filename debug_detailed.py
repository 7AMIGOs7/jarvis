import sys
sys.path.insert(0, 'src')

print("=== ДЕТАЛЬНЫЙ ЗАПУСК ДЖАРВИСА ===")

try:
    from jarvis.daemon import main
    print(" Джарвис загружен")
    
    # Добавим отладочную информацию
    import logging
    logging.basicConfig(level=logging.DEBUG)
    
    print(" Запускаем main()...")
    result = main()
    print(f" main() завершился с результатом: {result}")
    
except Exception as e:
    print(f" Ошибка при запуске: {e}")
    import traceback
    traceback.print_exc()
