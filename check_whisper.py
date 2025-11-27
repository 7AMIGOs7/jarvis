import sys
sys.path.insert(0, 'src')

print("=== ПРОВЕРКА WHISPER МОДЕЛИ ===")

try:
    from faster_whisper import WhisperModel
    print(" WhisperModel импортирован")
    
    # Пробуем загрузить модель (это может быть причиной молчаливого падения)
    print("Пробуем загрузить модель whisper...")
    model = WhisperModel("base")
    print(" Модель whisper загружена")
    
except Exception as e:
    print(f" Ошибка whisper: {e}")
    import traceback
    traceback.print_exc()
