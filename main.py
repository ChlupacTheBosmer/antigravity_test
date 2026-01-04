import sys
import os
# Ensure we can import from the current directory
sys.path.append(os.getcwd())

from math_ops import perform_matrix_multiplication

def main():
    print('Starting modular python script...')
    result = perform_matrix_multiplication()
    print(f'Calculation Result (Mean): {result:.4f}')
    print('Modular workflow verification successful.')

if __name__ == '__main__':
    main()
