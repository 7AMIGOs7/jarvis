import sys
sys.path.insert(0, 'src')

print("=== ЗАПУСК ГОЛОСОВОГО ДЖАРВИСА ===")

try:
    from src.jarvis.daemon import main
    print(" Джарвис загружен")
    print(" Голосовой ассистент запускается...")
    print("  Говорите в микрофон для взаимодействия")
    print("  Для остановки нажмите Ctrl+C")
    main()


except KeyboardInterrupt:
    print("\n Джарвис остановлен")
except Exception as e:
    print(f" Ошибка: {e}")
    import traceback
    traceback.print_exc()

