import sys
sys.path.insert(0, 'src')

print("=== ПРОВЕРКА КОНКРЕТНЫХ ОШИБОК ===")

# Проверяем каждый модуль отдельно с детальными ошибками
modules_to_check = [
    ('jarvis.memory.db', 'Database'),
    ('jarvis.memory.conversation', 'DialogueMemory'),
    ('jarvis.output.tts', 'create_tts_engine'),
    ('jarvis.listening.listener', 'VoiceListener'),
    ('jarvis.tools.external.mcp_client', 'MCPClient')
]

for module_name, class_name in modules_to_check:
    try:
        module = __import__(module_name, fromlist=[class_name])
        cls = getattr(module, class_name)
        print(f" {module_name}.{class_name} - OK")
    except Exception as e:
        print(f" {module_name}.{class_name} - {e}")
        import traceback
        traceback.print_exc()
        print("---")

print("\n=== ПРОВЕРКА WHISPER ===")
try:
    from faster_whisper import WhisperModel
    print(" faster_whisper - OK")
except Exception as e:
    print(f" faster_whisper - {e}")
