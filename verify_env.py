import sys
import os

print(f'Python Executable: {sys.executable}')
print(f'CWD: {os.getcwd()}')

try:
    import torch
    print(f'Torch Version: {torch.__version__}')
    print(f'CUDA Available: {torch.cuda.is_available()}')
    if torch.cuda.is_available():
        print(f'CUDA Device Name: {torch.cuda.get_device_name(0)}')
except ImportError:
    print('Torch not installed')

print('Environment verification complete.')
