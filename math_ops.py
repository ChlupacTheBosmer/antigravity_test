import torch

def perform_matrix_multiplication(size=1000):
    print(f'Creating two random matrices of size {size}x{size}...')
    if torch.cuda.is_available():
        device = torch.device('cuda')
        print('Using CUDA device for calculation.')
    else:
        device = torch.device('cpu')
        print('Using CPU for calculation.')
    
    a = torch.randn(size, size, device=device)
    b = torch.randn(size, size, device=device)
    
    print('Multiplying...')
    c = torch.matmul(a, b)
    return c.mean().item()
