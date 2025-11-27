import sys
sys.path.insert(0, 'src')

print("=== ЗАПУСК БЕЗ WHISPER ===")

try:
    # Пропускаем проблемные импорты
    import jarvis.daemon
    
    # Заменяем проблемную функцию
    original_main = jarvis.daemon.main
    
    def safe_main():
        print(" Безопасный запуск...")
        try:
            return original_main()
        except Exception as e:
            print(f" Ошибка в main(): {e}")
            import traceback
            traceback.print_exc()
    
    jarvis.daemon.main = safe_main
    jarvis.daemon.main()
    
except Exception as e:
    print(f" Фатальная ошибка: {e}")
    import traceback
    traceback.print_exc()
