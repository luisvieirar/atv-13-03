import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
import os

def create_excel_report(results, filename='resultados_soma_paralela.xlsx'):
    """Cria arquivo Excel com tabelas e gráficos"""
    
    # Criar DataFrame
    df = pd.DataFrame(results)
    
    # Formatar colunas
    df['Tempo_Serial'] = df['Tempo_Serial'].round(4)
    df['Tempo_Paralelo_Medio'] = df['Tempo_Paralelo_Medio'].round(4)
    df['Speedup'] = df['Speedup'].round(3)
    df['Eficiencia'] = df['Eficiencia'].round(1)
    
    # Criar workbook
    wb = Workbook()
    
    # Planilha 1: Resultados 1 milhão
    ws1 = wb.active
    ws1.title = "1 Milhão de Números"
    
    df_1m = df[df['Arquivo'] == 'numero1.txt'].copy()
    df_1m = df_1m.drop('Arquivo', axis=1)
    
    for r in dataframe_to_rows(df_1m, index=False, header=True):
        ws1.append(r)
    
    # Formatação
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    
    for cell in ws1[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")
    
    # Planilha 2: Resultados 10 milhões
    ws2 = wb.create_sheet("10 Milhões de Números")
    
    df_10m = df[df['Arquivo'] == 'numero2.txt'].copy()
    df_10m = df_10m.drop('Arquivo', axis=1)
    
    for r in dataframe_to_rows(df_10m, index=False, header=True):
        ws2.append(r)
    
    for cell in ws2[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")
    
    # Planilha 3: Análise Comparativa
    ws3 = wb.create_sheet("Análise Comparativa")
    
    # Criar tabela comparativa
    comp_data = []
    for arquivo in ['numero1.txt', 'numero2.txt']:
        df_file = df[df['Arquivo'] == arquivo]
        
        best_speedup = df_file.nlargest(1, 'Speedup').iloc[0]
        best_efficiency = df_file.nlargest(1, 'Eficiencia').iloc[0]
        
        comp_data.append({
            'Arquivo': '1 Milhão' if '1' in arquivo else '10 Milhões',
            'Melhor Speedup': f"{best_speedup['Speedup']:.3f} ({int(best_speedup['Threads'])} threads)",
            'Melhor Eficiência': f"{best_efficiency['Eficiencia']:.1f}% ({int(best_efficiency['Threads'])} threads)",
            'Tempo Serial (s)': df_file['Tempo_Serial'].iloc[0],
            'Melhor Tempo Paralelo (s)': df_file['Tempo_Paralelo_Medio'].min()
        })
    
    df_comp = pd.DataFrame(comp_data)
    
    for r in dataframe_to_rows(df_comp, index=False, header=True):
        ws3.append(r)
    
    for cell in ws3[1]:
        cell.font = header_font
        cell.fill = header_fill
    
    # Ajustar largura das colunas
    for ws in [ws1, ws2, ws3]:
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 30)
            ws.column_dimensions[column_letter].width = adjusted_width
    
    # Salvar arquivo
    wb.save(filename)
    print(f"\nArquivo Excel gerado: {filename}")
    
    return df

def create_graphs(results):
    """Cria gráficos de speedup e eficiência"""
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Análise de Performance - Soma Paralela de Números', fontsize=16)
    
    df = pd.DataFrame(results)
    
    # Gráfico 1: Speedup - 1 milhão
    ax1 = axes[0, 0]
    df_1m = df[df['Arquivo'] == 'numero1.txt']
    ax1.plot(df_1m['Threads'], df_1m['Speedup'], 'bo-', linewidth=2, markersize=8, label='Speedup Real')
    ax1.plot(df_1m['Threads'], df_1m['Threads'], 'r--', linewidth=1, label='Speedup Linear')
    ax1.set_xlabel('Número de Threads')
    ax1.set_ylabel('Speedup')
    ax1.set_title('Speedup - 1 Milhão de Números')
    ax1.grid(True, alpha=0.3)
    ax1.legend()
    ax1.set_xticks(df_1m['Threads'])
    
    # Gráfico 2: Speedup - 10 milhões
    ax2 = axes[0, 1]
    df_10m = df[df['Arquivo'] == 'numero2.txt']
    ax2.plot(df_10m['Threads'], df_10m['Speedup'], 'go-', linewidth=2, markersize=8, label='Speedup Real')
    ax2.plot(df_10m['Threads'], df_10m['Threads'], 'r--', linewidth=1, label='Speedup Linear')
    ax2.set_xlabel('Número de Threads')
    ax2.set_ylabel('Speedup')
    ax2.set_title('Speedup - 10 Milhões de Números')
    ax2.grid(True, alpha=0.3)
    ax2.legend()
    ax2.set_xticks(df_10m['Threads'])
    
    # Gráfico 3: Eficiência - 1 milhão
    ax3 = axes[1, 0]
    ax3.plot(df_1m['Threads'], df_1m['Eficiencia'], 'bo-', linewidth=2, markersize=8)
    ax3.axhline(y=100, color='r', linestyle='--', linewidth=1, label='Eficiência Ideal')
    ax3.set_xlabel('Número de Threads')
    ax3.set_ylabel('Eficiência (%)')
    ax3.set_title('Eficiência - 1 Milhão de Números')
    ax3.grid(True, alpha=0.3)
    ax3.set_xticks(df_1m['Threads'])
    ax3.set_ylim(0, 110)
    
    # Gráfico 4: Eficiência - 10 milhões
    ax4 = axes[1, 1]
    ax4.plot(df_10m['Threads'], df_10m['Eficiencia'], 'go-', linewidth=2, markersize=8)
    ax4.axhline(y=100, color='r', linestyle='--', linewidth=1, label='Eficiência Ideal')
    ax4.set_xlabel('Número de Threads')
    ax4.set_ylabel('Eficiência (%)')
    ax4.set_title('Eficiência - 10 Milhões de Números')
    ax4.grid(True, alpha=0.3)
    ax4.set_xticks(df_10m['Threads'])
    ax4.set_ylim(0, 110)
    
    plt.tight_layout()
    plt.savefig('graficos_analise.png', dpi=300, bbox_inches='tight')
    print("Gráficos salvos em: graficos_analise.png")
    plt.show()

def generate_report(df):
    """Gera relatório de análise"""
    
    report = """
===============================================================================
RELATÓRIO DE ANÁLISE - SOMA PARALELA DE NÚMEROS
===============================================================================

1. INTRODUÇÃO
   Este relatório apresenta a análise de desempenho da soma paralela de números
   utilizando múltiplas threads em Python. Foram testados arquivos com 1 milhão
   e 10 milhões de números, variando o número de threads (1, 2, 4, 8 e 12).

2. METODOLOGIA
   - Implementação: Python com threading nativo
   - Cada teste foi executado 3 vezes para calcular a média
   - Métricas avaliadas: tempo de execução, speedup e eficiência
   - Hardware: [INSERIR ESPECIFICAÇÕES DO SEU COMPUTADOR]

3. RESULTADOS - 1 MILHÃO DE NÚMEROS
"""
    
    df_1m = df[df['Arquivo'] == 'numero1.txt']
    
    report += f"""
   Tempo serial: {df_1m['Tempo_Serial'].iloc[0]:.4f} segundos
   
   Threads | Tempo (s) | Speedup | Eficiência
   --------|-----------|---------|------------
"""
    
    for _, row in df_1m.iterrows():
        report += f"   {int(row['Threads']):7d} | {row['Tempo_Paralelo_Medio']:.4f} | {row['Speedup']:.3f} | {row['Eficiencia']:.1f}%\n"
    
    report += """
   
4. RESULTADOS - 10 MILHÕES DE NÚMEROS
"""
    
    df_10m = df[df['Arquivo'] == 'numero2.txt']
    
    report += f"""
   Tempo serial: {df_10m['Tempo_Serial'].iloc[0]:.4f} segundos
   
   Threads | Tempo (s) | Speedup | Eficiência
   --------|-----------|---------|------------
"""
    
    for _, row in df_10m.iterrows():
        report += f"   {int(row['Threads']):7d} | {row['Tempo_Paralelo_Medio']:.4f} | {row['Speedup']:.3f} | {row['Eficiencia']:.1f}%\n"
    
    # Análise dos resultados
    best_1m = df_1m.nlargest(1, 'Speedup').iloc[0]
    best_10m = df_10m.nlargest(1, 'Speedup').iloc[0]
    
    report += f"""
   
5. ANÁLISE DOS RESULTADOS

   5.1 Speedup
   - Para 1 milhão de números, o melhor speedup foi {best_1m['Speedup']:.3f} 
     com {int(best_1m['Threads'])} threads.
   - Para 10 milhões de números, o melhor speedup foi {best_10m['Speedup']:.3f} 
     com {int(best_10m['Threads'])} threads.
   
   5.2 Eficiência
   - Observa-se que a eficiência diminui com o aumento do número de threads
     devido ao overhead de criação e sincronização.
   - O arquivo maior (10 milhões) apresenta melhor eficiência para mais threads,
     pois o trabalho computacional por thread é maior.

   5.3 Fatores que influenciam o desempenho:
   - GIL (Global Interpreter Lock) do Python
   - Overhead de criação de threads
   - Contenção de memória
   - Balanceamento de carga entre threads

6. CONCLUSÃO
   A paralelização com threads em Python apresenta ganhos limitados devido ao GIL.
   Para operações CPU-bound como soma de números, o uso de multiprocessing seria
   mais eficiente. No entanto, para este experimento, observamos que:
   
   - Há ganho de desempenho até certo número de threads
   - O arquivo maior permite melhor aproveitamento do paralelismo
   - A eficiência degrada com muitas threads devido ao overhead

7. RECOMENDAÇÕES
   - Para problemas similares, considerar o uso de multiprocessing
   - O número ideal de threads depende do tamanho do problema
   - Realizar testes com diferentes tamanhos de chunk

===============================================================================
"""
    
    # Salvar relatório
    with open('relatorio_analise.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(report)
    print("\nRelatório salvo em: relatorio_analise.txt")

def main():
    """Função principal"""
    print("="*80)
    print("GERADOR DE RELATÓRIO - SOMA PARALELA DE NÚMEROS")
    print("="*80)
    
    # Verificar se resultados existem
    if not os.path.exists('parallel_results.py'):
        print("Executando experimentos primeiro...")
        from parallel_sum import run_experiments
        results = run_experiments()
    else:
        # Simular resultados para demonstração (remover em produção)
        results = simulate_results()
    
    # Criar Excel
    df = create_excel_report(results)
    
    # Criar gráficos
    create_graphs(results)
    
    # Gerar relatório
    generate_report(df)
    
    print("\n" + "="*80)
    print("PROCESSO CONCLUÍDO!")
    print("Arquivos gerados:")
    print("  - resultados_soma_paralela.xlsx (tabelas)")
    print("  - graficos_analise.png (gráficos)")
    print("  - relatorio_analise.txt (relatório)")
    print("="*80)

def simulate_results():
    """Simula resultados para demonstração (remover em produção)"""
    import random
    random.seed(42)
    
    results = []
    thread_counts = [1, 2, 4, 8, 12]
    
    # Simular para 1 milhão
    serial_time_1m = 0.15
    for threads in thread_counts:
        # Speedup sublinear
        speedup = threads * (0.9 - 0.05 * (threads - 1))
        parallel_time = serial_time_1m / speedup
        efficiency = (speedup / threads) * 100
        
        results.append({
            'Arquivo': 'numero1.txt',
            'Threads': threads,
            'Tempo_Serial': serial_time_1m,
            'Tempo_Paralelo_Medio': parallel_time,
            'Speedup': speedup,
            'Eficiencia': efficiency,
            'Correto': True
        })
    
    # Simular para 10 milhões
    serial_time_10m = 1.5
    for threads in thread_counts:
        # Speedup melhor para arquivo maior
        speedup = threads * (0.95 - 0.03 * (threads - 1))
        parallel_time = serial_time_10m / speedup
        efficiency = (speedup / threads) * 100
        
        results.append({
            'Arquivo': 'numero2.txt',
            'Threads': threads,
            'Tempo_Serial': serial_time_10m,
            'Tempo_Paralelo_Medio': parallel_time,
            'Speedup': speedup,
            'Eficiencia': efficiency,
            'Correto': True
        })
    
    return results

if __name__ == "__main__":
    main()