import sys
sys.path.insert(0, 'src')

print("=== ПРОВЕРКА VOICE LISTENER ===")

try:
    from jarvis.listening.listener import VoiceListener
    print(" VoiceListener импортирован")
    
    # Пробуем создать экземпляр
    from jarvis.config import load_settings
    from jarvis.memory.db import Database
    from jarvis.memory.conversation import DialogueMemory
    from jarvis.output.tts import create_tts_engine
    
    cfg = load_settings()
    db = Database(cfg.db_path, cfg.sqlite_vss_path)
    memory = DialogueMemory(inactivity_timeout=cfg.dialogue_memory_timeout)
    tts = create_tts_engine(engine=cfg.tts_engine, enabled=cfg.tts_enabled)
    
    listener = VoiceListener(db, cfg, tts, memory)
    print(" VoiceListener создан")
    
except Exception as e:
    print(f" Ошибка VoiceListener: {e}")
    import traceback
    traceback.print_exc()
