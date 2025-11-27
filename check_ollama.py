import sys
sys.path.insert(0, 'src')

print("=== ПРОВЕРКА OLLAMA ===")

try:
    from jarvis.config import load_settings
    cfg = load_settings()
    print(f"Ollama URL: {cfg.ollama_base_url}")
    print(f"Ollama модель: {cfg.ollama_chat_model}")
    
    # Проверим доступность Ollama
    import requests
    try:
        response = requests.get(f"{cfg.ollama_base_url}/api/tags", timeout=5)
        if response.status_code == 200:
            print(" Ollama доступен")
            models = response.json().get('models', [])
            if models:
                print("Доступные модели:")
                for model in models:
                    print(f"  - {model.get('name')}")
            else:
                print(" Нет доступных моделей в Ollama")
        else:
            print(f" Ollama недоступен: {response.status_code}")
    except Exception as e:
        print(f" Ошибка подключения к Ollama: {e}")
        
except Exception as e:
    print(f" Ошибка: {e}")
