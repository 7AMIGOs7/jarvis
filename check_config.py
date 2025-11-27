import sys
sys.path.insert(0, 'src')

# Проверяем конфигурацию
from jarvis.config import load_settings
print("=== ПРОВЕРКА КОНФИГУРАЦИИ ===")
try:
    settings = load_settings()
    print(" Настройки загружены:")
    for key, value in settings.items():
        print(f"  {key}: {value}")
except Exception as e:
    print(f" Ошибка загрузки настроек: {e}")
