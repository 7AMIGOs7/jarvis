import sys
sys.path.insert(0, 'src')

print("=== ДЕТАЛЬНАЯ ПРОВЕРКА НАСТРОЕК ===")

try:
    from jarvis.config import load_settings
    cfg = load_settings()
    print(" Настройки загружены")
    
    # Проверяем критические настройки
    critical_settings = [
        'db_path', 'sqlite_vss_path', 'tts_enabled', 'tts_engine',
        'dialogue_memory_timeout', 'ollama_base_url', 'ollama_chat_model'
    ]
    
    for setting in critical_settings:
        value = getattr(cfg, setting, 'NOT SET')
        print(f"  {setting}: {value}")
        
except Exception as e:
    print(f" Ошибка загрузки настроек: {e}")
    import traceback
    traceback.print_exc()

print("\n=== ПРОВЕРКА БАЗЫ ДАННЫХ ===")
try:
    from jarvis.memory.db import Database
    db = Database(cfg.db_path, cfg.sqlite_vss_path)
    print(" База данных инициализирована")
    db.close()
except Exception as e:
    print(f" Ошибка базы данных: {e}")

print("\n=== ПРОВЕРКА TTS ===")
try:
    from jarvis.output.tts import create_tts_engine
    tts = create_tts_engine(
        engine=cfg.tts_engine,
        enabled=cfg.tts_enabled,
        voice=cfg.tts_voice,
        rate=cfg.tts_rate
    )
    print(f" TTS инициализирован: {tts.enabled}")
    if tts.enabled:
        tts.start()
        tts.stop()
except Exception as e:
    print(f" Ошибка TTS: {e}")
