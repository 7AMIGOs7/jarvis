import sys
sys.path.insert(0, 'src')
import traceback

print("=== ПОШАГОВЫЙ ЗАПУСК ===")

def step_by_step():
    try:
        print("1. Импортируем jarvis.daemon...")
        import jarvis.daemon
        print("    Успешно")
        
        print("2. Загружаем настройки...")
        from jarvis.config import load_settings
        cfg = load_settings()
        print("    Настройки загружены")
        
        print("3. Инициализируем базу данных...")
        from jarvis.memory.db import Database
        db = Database(cfg.db_path, cfg.sqlite_vss_path)
        print("    База данных создана")
        
        print("4. Инициализируем память диалога...")
        from jarvis.memory.conversation import DialogueMemory
        memory = DialogueMemory(inactivity_timeout=cfg.dialogue_memory_timeout)
        print("    Память создана")
        
        print("5. Инициализируем TTS...")
        from jarvis.output.tts import create_tts_engine
        tts = create_tts_engine(
            engine=cfg.tts_engine,
            enabled=cfg.tts_enabled,
            voice=cfg.tts_voice,
            rate=cfg.tts_rate
        )
        print(f"    TTS создан: {tts.enabled}")
        
        print("6. Запускаем main()...")
        jarvis.daemon.main()
        
    except SystemExit as e:
        print(f" Программа завершилась с кодом: {e.code}")
    except Exception as e:
        print(f" Ошибка: {e}")
        traceback.print_exc()

step_by_step()
