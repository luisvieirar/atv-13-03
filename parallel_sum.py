import threading
import time
import os
from queue import Queue
import multiprocessing

class ParallelSum:
    def __init__(self, filename, num_threads):
        self.filename = filename
        self.num_threads = num_threads
        self.numbers = []
        self.total_sum = 0
        self.lock = threading.Lock()
        
    def load_numbers(self):
        """Carrega números do arquivo em memória"""
        with open(self.filename, 'r') as f:
            self.numbers = [int(line.strip()) for line in f if line.strip()]
    
    def sum_worker(self, chunk_indices, results, index):
        """Worker que soma um chunk específico"""
        start, end = chunk_indices
        partial_sum = sum(self.numbers[start:end])
        results[index] = partial_sum
    
    def sum_with_threads(self):
        """Executa soma paralela com threads"""
        self.load_numbers()
        chunk_size = len(self.numbers) // self.num_threads
        
        # Preparar chunks
        chunks = []
        for i in range(self.num_threads):
            start = i * chunk_size
            end = start + chunk_size if i < self.num_threads - 1 else len(self.numbers)
            chunks.append((start, end))
        
        # Criar estrutura para resultados
        results = [0] * self.num_threads
        threads = []
        
        start_time = time.time()
        
        # Criar e iniciar threads
        for i in range(self.num_threads):
            thread = threading.Thread(target=self.sum_worker, args=(chunks[i], results, i))
            threads.append(thread)
            thread.start()
        
        # Aguardar todas as threads
        for thread in threads:
            thread.join()
        
        # Somar resultados parciais
        total = sum(results)
        end_time = time.time()
        
        return total, end_time - start_time

def generate_numbers_file(filename, num_numbers, seed=42):
    """Gera arquivo com números aleatórios"""
    import random
    random.seed(seed)
    
    with open(filename, 'w') as f:
        for _ in range(num_numbers):
            f.write(f"{random.randint(-100, 100)}\n")
    
    # Calcular soma total
    total = 0
    with open(filename, 'r') as f:
        for line in f:
            total += int(line.strip())
    
    print(f"Arquivo gerado: {filename}")
    print(f"Número de linhas: {num_numbers}")
    print(f"Soma total dos valores: {total}")
    return total

def run_experiments():
    """Executa experimentos com diferentes números de threads"""
    thread_counts = [1, 2, 4, 8, 12]
    files = ['numero1.txt', 'numero2.txt']
    results = []
    
    print("="*80)
    print("EXPERIMENTOS COM SOMA PARALELA")
    print("="*80)
    
    for filename in files:
        print(f"\n--- ARQUIVO: {filename} ---")
        
        # Obter soma serial para referência
        from serial_sum import sum_serial
        serial_total, serial_time = sum_serial(filename)
        
        for num_threads in thread_counts:
            print(f"\nTestando com {num_threads} thread(s)...")
            
            # Executar múltiplas vezes para média
            times = []
            totals = []
            
            for run in range(3):  # 3 execuções para média
                parallel_sum = ParallelSum(filename, num_threads)
                total, exec_time = parallel_sum.sum_with_threads()
                times.append(exec_time)
                totals.append(total)
                
                # Verificar se soma está correta
                if total != serial_total:
                    print(f"  Run {run+1}: ERRO - Soma incorreta! Esperado: {serial_total}, Obtido: {total}")
            
            # Calcular média
            avg_time = sum(times) / len(times)
            speedup = serial_time / avg_time
            efficiency = (speedup / num_threads) * 100
            
            results.append({
                'Arquivo': filename,
                'Threads': num_threads,
                'Tempo_Serial': serial_time,
                'Tempo_Paralelo_Medio': avg_time,
                'Speedup': speedup,
                'Eficiencia': efficiency,
                'Correto': all(t == serial_total for t in totals)
            })
            
            print(f"  Tempo médio: {avg_time:.4f}s")
            print(f"  Speedup: {speedup:.3f}")
            print(f"  Eficiência: {efficiency:.1f}%")
    
    return results

if __name__ == "__main__":
    # Gerar arquivos se não existirem
    if not os.path.exists('numero1.txt'):
        generate_numbers_file('numero1.txt', 1_000_000)
    
    if not os.path.exists('numero2.txt'):
        generate_numbers_file('numero2.txt', 10_000_000)
    
    # Executar experimentos
    results = run_experiments()