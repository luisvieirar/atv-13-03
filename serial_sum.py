import time
import os

def sum_serial(filename):
    """Soma serial dos números no arquivo"""
    start_time = time.time()
    
    total = 0
    with open(filename, 'r') as f:
        for line in f:
            if line.strip():
                total += int(line.strip())
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    return total, execution_time

def main():
    # Testar com ambos os arquivos
    files = ['numero1.txt', 'numero2.txt']
    
    print("="*60)
    print("SOLUÇÃO SERIAL - SOMA DE NÚMEROS")
    print("="*60)
    
    for filename in files:
        if os.path.exists(filename):
            total, exec_time = sum_serial(filename)
            
            # Obter número de linhas
            with open(filename, 'r') as f:
                num_lines = sum(1 for line in f if line.strip())
            
            print(f"\nArquivo: {filename}")
            print(f"Número de linhas: {num_lines}")
            print(f"Soma total: {total}")
            print(f"Tempo de execução: {exec_time:.4f} segundos")
            print("-"*40)

if __name__ == "__main__":
    main()