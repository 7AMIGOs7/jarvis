import sys
sys.path.insert(0, 'src')

from jarvis.main import main
import os

# Принудительно устанавливаем порт
os.environ['JARVIS_PORT'] = '8080'
print(" Запускаем Джарвис на порту 8080...")
main()
