import sys
sys.path.insert(0, 'src')

print("=== ЗАПУСК ДЖАРВИСА С АРГУМЕНТАМИ ===")

try:
    from jarvis.daemon import main
    print("Запускаем с аргументами командной строки...")
    
    # Имитируем аргументы командной строки
    import sys as sys_module
    sys_module.argv = ['jarvis', '--verbose']  # Добавляем аргументы
    
    main()
    
except Exception as e:
    print(f"Ошибка: {e}")
    import traceback
    traceback.print_exc()
