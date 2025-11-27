import sys
sys.path.insert(0, 'src')
import os

# Устанавливаем конкретное аудиоустройство (ваш микрофон fifine)
os.environ['JARVIS_AUDIO_INPUT_DEVICE'] = '1'  # Микрофон (fifine Microphone)
os.environ['JARVIS_AUDIO_OUTPUT_DEVICE'] = '5'  # Динамики (Realtek(R) Audio)

print(f"Аудиоустройства: Input={os.environ.get('JARVIS_AUDIO_INPUT_DEVICE')}, Output={os.environ.get('JARVIS_AUDIO_OUTPUT_DEVICE')}")

try:
    from jarvis.daemon import main
    print(" Запускаем голосового Джарвиса...")
    main()
except Exception as e:
    print(f" Ошибка: {e}")
    import traceback
    traceback.print_exc()
