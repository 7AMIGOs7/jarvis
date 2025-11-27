import sys
sys.path.insert(0, 'src')

print("=== ЗАПУСК ГОЛОСОВОГО ДЖАРВИСА ===")
print(" Ассистент запускается...")
print("  Говорите в микрофон для взаимодействия") 
print("  Для остановки нажмите Ctrl+C")

try:
    # Импортируем и запускаем напрямую
    import jarvis.daemon
    jarvis.daemon.main()
    
except KeyboardInterrupt:
    print("\n Джарвис остановлен по запросу пользователя")
except Exception as e:
    print(f" Ошибка запуска: {e}")
    import traceback
    traceback.print_exc()
