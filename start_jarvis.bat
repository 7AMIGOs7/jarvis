@echo off
echo джарвис пидорас...
E:\jarvis\.mamba_env\python.exe -c "import sys; sys.path.insert(0, 'src'); import jarvis.daemon; jarvis.daemon.main()"
pause
