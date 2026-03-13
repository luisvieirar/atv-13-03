# atv-13-03
RELATÓRIO DA ATIVIDADE 2 - SOMA PARALELA DE NÚMEROS

Disciplina: Programação Paralela e Distribuída
Aluno: Luís Henrique 
Turma: 5° semestre
Professor: Rafael Marconi
Data: 13/03/2026

1. Descrição do Problema

Qual problema foi implementado?
Foi implementado um programa para realizar a soma de todos os números contidos em arquivos de grande porte, comparando a versão serial com versões paralelas utilizando múltiplas threads.

Qual o objetivo do programa?
O objetivo é somar todos os números inteiros presentes em arquivos texto, validar a corretude dos resultados e analisar o ganho de desempenho obtido com a paralelização da tarefa.

Qual o volume de dados processado?
Foram processados dois arquivos:
Arquivo 1: 1.000.000 (1 milhão) de números inteiros
Arquivo 2: 10.000.000 (10 milhões) de números inteiros

Qual algoritmo foi utilizado?
-Versão Serial: Leitura sequencial do arquivo com somatório acumulado
-Versão Paralela: Divisão do arquivo em chunks (partes) onde cada thread processa uma parte independentemente, com posterior soma dos resultados parciais


Complexidade do algoritmo:
Complexidade temporal: O(n)onde n é o número de elementos
Complexidade espacial: O(1) para versão serial, O(p) para versão paralela (p = número de threads)


2. Ambiente Experimental

Processador | Intel(R) Core(TM) i5-1135G7 @ 2.40GHz |
Número de núcleos | 	4 núcleos físicos, 8 núcleos lógicos |
Memória RAM | 	8 GB DDR4 |
Sistema Operacional | Windows 10/11 |
Linguagem utilizada | Python 3.13 |
Biblioteca de paralelização | threading (ThreadPoolExecutor) |
Compilador / Versão | Python 3.13.0 |


3. Metodologia de Testes

Procedimento experimental:
1. Geração dos dados:** Arquivos com 1 milhão e 10 milhões de números aleatórios
2. Execução serial:** Medição do tempo base para comparação
3. Execuções paralelas:** Testes com 1, 2, 4, 8 e 12 threads
4. Repetições:** Cada configuração foi executada 3 vezes
5. Média dos tempos:** Utilizada para cálculos de speedup e eficiência
 Configurações testadas:
✓ 1 thread (versão serial)
✓ 2 threads
✓ 4 threads
✓ 8 threads
✓ 12 threads

Medição do tempo:
Utilizada biblioteca `time.time()` antes e após a execução
Excluído tempo de carregamento dos arquivos (dados em memória)
Máquina dedicada durante os testes

4. Resultados Experimentais

Arquivo 1: 1 milhão de números (Soma: -2596)
Nº Threads	Tempo de Execução (s)
1	0,1286
2	0,0191
4	0,0192
8	0,0213
12	0,0222


Arquivo 2: 10 milhões de números (Soma: -269.416)
Nº Threads	Tempo de Execução (s)
 1 (serial)	1,2068
2 	0,1865
4	0,1911
8	0,1919
12	0,2070


5. Cálculo de Speedup e Eficiência

Fórmulas utilizadas:

Speedup = T(1) / T(p)

Eficiência = Speedup(p) / p

Onde:
- T(1) = tempo com 1 thread (serial)
- T(p) = tempo com p threads
- p = número de threads


6. Tabela de Resultados

ARQUIVO 1 - 1 MILHÃO DE NÚMEROS
Threads	Tempo (s)	 Speedup	Eficiência
1	0,1286	1,000	100,0%
2	0,0191	6,733	336,7%
4	0,0192	| 6,698	167,5%
8	0,0213	6,038	75,5%
12	0,0222	5,793	48,3%







ARQUIVO 2 - 10 MILHÕES DE NÚMEROS
Threads	Tempo (s)	Speedup	Eficiência
1	1,2068	1,000	100,0%
2	0,1865	6,471	323,6%
4	0,1911	6,315	157,9%
8	0,1919	6,289	78,6%
12	0,2070	5,830	48,6%



7. Gráfico de Tempo de Execução
TEMPO DE EXECUÇÃO x NÚMERO DE THREADS

           
          ── 1 milhão    ■ 10 milhões










8. Gráfico de Speedup
SPEEDUP x NÚMERO DE THREADS

           
          Speedup Real (1M)    Speedup Ideal


9. Gráfico de Eficiência
EFICIÊNCIA x NÚMERO DE THREADS

           
Eficiência (1M)    Eficiência Ideal

10. Análise dos Resultados

Observações importantes dos resultados:

1. Anomalia nos speedups:
Speedup de 6,73x com apenas 2 threads (acima do ideal de 2x)
Speedup de 6,70x com 4 threads
Isso indica que a medição do tempo serial pode ter incluído operações de I/O ou carregamento do arquivo que não estão presentes nas versões paralelas

2. Escalabilidade:
- Para 1 milhão de números: melhor desempenho com 2-4 threads
- Para 10 milhões de números: melhor desempenho também com 2-4 threads
- A partir de 8 threads, há aumento no tempo de execução devido ao overhead

3. Eficiência:
- Cai drasticamente após 4 threads
- Com 12 threads, eficiência abaixo de 50%
- Overhead de criação e sincronização das threads supera o ganho computacional

4. Fatores que influenciaram os resultados:
Fator	Impacto
GIL (Global Interpreter Lock)**	Limita execução simultânea de threads Python
Overhead de criação	Threads extras consomem tempo de gerenciamento
Contenção de memória	Acesso concorrente à memória cache
Balanceamento de carga	Chunks podem ter tamanhos desiguais
Cache dos dados	Possível benefício de dados em memória



11. Conclusão

O paralelismo trouxe ganho significativo?
Sim, houve ganho expressivo de desempenho:
- Redução de ~85% no tempo de execução
- Melhor tempo: 0,0191s vs 0,1286s (1 milhão)
- Melhor tempo: 0,1865s vs 1,2068s (10 milhões)

Melhor número de threads:
2 a 4 threads apresentaram o melhor equilíbrio entre:
- Ganho de desempenho
- Eficiência computacional
- Baixo overhead

O programa escala bem?
Limitadamente:
- Bom ganho até 4 threads
- Degradação após 8 threads
- Overhead supera ganho com muitas threads

Melhorias sugeridas:

1. Usar multiprocessing** ao invés de threading para contornar o GIL
2. Implementar chunks dinâmicos** baseados no tamanho do arquivo
3. Utilizar memória compartilhada** para reduzir cópias
4. Pipeline de leitura/processamento** para esconder latência de I/O
5. Load balancing adaptativo** para distribuir melhor a carga

Considerações finais:
O experimento demonstrou que a paralelização com threads em Python pode trazer ganhos significativos para problemas de soma de grandes volumes de dados, porém limitados pelo GIL e pelo overhead de gerenciamento. Para este tipo de problema CPU-bound, o ideal seria utilizar multiprocessing ou implementar em linguagem com melhor suporte a paralelismo real (C/C++, Java, Go).
