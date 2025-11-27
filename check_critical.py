import sys
sys.path.insert(0, 'src')

print("=== ПРОВЕРКА КРИТИЧЕСКИХ ЗАВИСИМОСТЕЙ ===")

# Проверяем самые важные модули
critical_modules = [
    'jarvis.config',
    'jarvis.memory.db',
    'jarvis.memory.conversation',
    'jarvis.output.tts',
    'jarvis.listening.listener'
]

for module in critical_modules:
    try:
        __import__(module)
        print(f" {module}")
    except Exception as e:
        print(f" {module}: {e}")
        
print("\n=== ПРОВЕРКА НАСТРОЕК ===")
try:
    from jarvis.config import load_settings
    cfg = load_settings()
    print(" Настройки загружены")
    print(f"  DB path: {cfg.db_path}")
    print(f"  TTS enabled: {cfg.tts_enabled}")
except Exception as e:
    print(f" Ошибка настроек: {e}")
