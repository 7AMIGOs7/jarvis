import sys
sys.path.insert(0, 'src')
import os

print("=== МИНИМАЛЬНЫЙ ЗАПУСК ДЖАРВИСА ===")

# Отключаем TTS если есть проблемы
os.environ['JARVIS_TTS_ENABLED'] = 'false'

try:
    from jarvis.daemon import main
    print(" Голосовой ассистент запускается...")
    print("  Говорите в микрофон")
    print("  Ctrl+C для остановки")
    main()
except KeyboardInterrupt:
    print("\n Джарвис остановлен")
except Exception as e:
    print(f" Ошибка: {e}")
    import traceback
    traceback.print_exc()
