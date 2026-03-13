"""
GERADOR DE GRÁFICOS - Atividade 2 de Programação Paralela
Gera todos os gráficos necessários para o relatório
"""

import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

# Dados reais da sua execução
threads = [1, 2, 4, 8, 12]

# Dados para 1 milhão de números
tempo_1m = [0.1286, 0.0191, 0.0192, 0.0213, 0.0222]
speedup_1m = [1.0, 6.733, 6.698, 6.038, 5.793]
eficiencia_1m = [100.0, 336.7, 167.5, 75.5, 48.3]

# Dados para 10 milhões de números
tempo_10m = [1.2068, 0.1865, 0.1911, 0.1919, 0.2070]
speedup_10m = [1.0, 6.471, 6.315, 6.289, 5.830]
eficiencia_10m = [100.0, 323.6, 157.9, 78.6, 48.6]

# Speedup ideal (linear)
speedup_ideal = threads

def configurar_grafico(titulo, xlabel, ylabel):
    """Configurações padrão para os gráficos"""
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    plt.title(titulo, fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)

# 1. GRÁFICO DE TEMPO DE EXECUÇÃO
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(threads, tempo_1m, 'bo-', linewidth=2, markersize=8, markerfacecolor='white', 
         markeredgewidth=2, label='1 milhão')
plt.plot(threads, tempo_10m, 'rs-', linewidth=2, markersize=8, markerfacecolor='white', 
         markeredgewidth=2, label='10 milhões')
plt.yscale('log')  # Escala logarítmica para melhor visualização
plt.xticks(threads)
plt.yticks([0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0], 
           ['0.01', '0.02', '0.05', '0.1', '0.2', '0.5', '1.0', '2.0'])
configurar_grafico('Tempo de Execução x Número de Threads', 
                  'Número de Threads', 'Tempo (s) - Escala Log')

# Destacar os melhores pontos
melhor_1m_idx = np.argmin(tempo_1m)
melhor_10m_idx = np.argmin(tempo_10m)
plt.plot(threads[melhor_1m_idx], tempo_1m[melhor_1m_idx], 'go', markersize=12, 
         label=f'Melhor 1M: {tempo_1m[melhor_1m_idx]:.4f}s')
plt.plot(threads[melhor_10m_idx], tempo_10m[melhor_10m_idx], 'yo', markersize=12, 
         label=f'Melhor 10M: {tempo_10m[melhor_10m_idx]:.4f}s')

# 2. GRÁFICO DE SPEEDUP
plt.subplot(2, 2, 2)
plt.plot(threads, speedup_ideal, 'k--', linewidth=2, label='Speedup Ideal')
plt.plot(threads, speedup_1m, 'bo-', linewidth=2, markersize=8, label='1 milhão')
plt.plot(threads, speedup_10m, 'rs-', linewidth=2, markersize=8, label='10 milhões')
plt.xticks(threads)
plt.yticks(range(0, 14, 2))
configurar_grafico('Speedup x Número de Threads', 
                  'Número de Threads', 'Speedup')

# Adicionar valores nos pontos
for i, (x, y1, y2) in enumerate(zip(threads, speedup_1m, speedup_10m)):
    plt.annotate(f'{y1:.1f}x', (x, y1), textcoords="offset points", 
                xytext=(0,10), ha='center', fontsize=8)
    plt.annotate(f'{y2:.1f}x', (x, y2), textcoords="offset points", 
                xytext=(0,-15), ha='center', fontsize=8)

# 3. GRÁFICO DE EFICIÊNCIA
plt.subplot(2, 2, 3)
plt.axhline(y=100, color='k', linestyle='--', linewidth=2, label='Eficiência Ideal (100%)')
plt.plot(threads, eficiencia_1m, 'bo-', linewidth=2, markersize=8, label='1 milhão')
plt.plot(threads, eficiencia_10m, 'rs-', linewidth=2, markersize=8, label='10 milhões')
plt.xticks(threads)
plt.yticks(range(0, 401, 50))
plt.ylim(0, 400)
configurar_grafico('Eficiência x Número de Threads', 
                  'Número de Threads', 'Eficiência (%)')

# Adicionar valores nos pontos
for i, (x, y1, y2) in enumerate(zip(threads, eficiencia_1m, eficiencia_10m)):
    plt.annotate(f'{y1:.1f}%', (x, y1), textcoords="offset points", 
                xytext=(0,10), ha='center', fontsize=8)
    plt.annotate(f'{y2:.1f}%', (x, y2), textcoords="offset points", 
                xytext=(0,-15), ha='center', fontsize=8)

# 4. GRÁFICO COMPARATIVO
plt.subplot(2, 2, 4)
x = np.arange(len(threads))
width = 0.35

bars1 = plt.bar(x - width/2, tempo_1m, width, label='1 milhão', color='blue', alpha=0.7)
bars2 = plt.bar(x + width/2, tempo_10m, width, label='10 milhões', color='red', alpha=0.7)

plt.xlabel('Número de Threads', fontsize=12)
plt.ylabel('Tempo (s)', fontsize=12)
plt.title('Comparação de Tempos - Barras', fontsize=14, fontweight='bold')
plt.xticks(x, threads)
plt.legend()
plt.grid(True, alpha=0.3, axis='y')

# Adicionar valores nas barras
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.4f}', ha='center', va='bottom', fontsize=7, rotation=45)

plt.tight_layout()

# Salvar gráfico
plt.savefig('graficos_execucao.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico 1 salvo: graficos_execucao.png")

# Segundo conjunto de gráficos - Análise detalhada
plt.figure(figsize=(14, 6))

# Gráfico de Speedup com destaque
plt.subplot(1, 2, 1)
plt.fill_between(threads, 0, speedup_ideal, alpha=0.1, color='gray', label='Região Ideal')
plt.plot(threads, speedup_ideal, 'k--', linewidth=2, label='Speedup Ideal')
plt.plot(threads, speedup_1m, 'bo-', linewidth=3, markersize=10, label='1 milhão')
plt.plot(threads, speedup_10m, 'rs-', linewidth=3, markersize=10, label='10 milhões')
plt.xticks(threads)
plt.yticks(range(0, 14, 2))
plt.xlabel('Número de Threads', fontsize=12)
plt.ylabel('Speedup', fontsize=12)
plt.title('Análise de Speedup - Comparativo', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)

# Destacar onde o speedup começa a cair
ponto_queda_1m = 4  # threads onde começa a cair
ponto_queda_10m = 4
plt.axvline(x=ponto_queda_1m, color='blue', linestyle=':', alpha=0.5, 
            label=f'Queda 1M ({ponto_queda_1m} threads)')
plt.axvline(x=ponto_queda_10m, color='red', linestyle=':', alpha=0.5, 
            label=f'Queda 10M ({ponto_queda_10m} threads)')

# Gráfico de Eficiência com destaque
plt.subplot(1, 2, 2)
plt.axhline(y=100, color='k', linestyle='--', linewidth=2, label='Eficiência Ideal')
plt.axhline(y=50, color='orange', linestyle=':', linewidth=1.5, alpha=0.7, label='Limiar 50%')
plt.plot(threads, eficiencia_1m, 'bo-', linewidth=3, markersize=10, label='1 milhão')
plt.plot(threads, eficiencia_10m, 'rs-', linewidth=3, markersize=10, label='10 milhões')
plt.xticks(threads)
plt.yticks(range(0, 401, 50))
plt.ylim(0, 400)
plt.xlabel('Número de Threads', fontsize=12)
plt.ylabel('Eficiência (%)', fontsize=12)
plt.title('Análise de Eficiência - Comparativo', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)

# Destacar onde eficiência cai abaixo de 50%
for i, (x, y1, y2) in enumerate(zip(threads, eficiencia_1m, eficiencia_10m)):
    if y1 < 50:
        plt.plot(x, y1, 'ro', markersize=12, markerfacecolor='none', markeredgewidth=2)
    if y2 < 50:
        plt.plot(x, y2, 'bo', markersize=12, markerfacecolor='none', markeredgewidth=2)

plt.tight_layout()
plt.savefig('graficos_analise_detalhada.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico 2 salvo: graficos_analise_detalhada.png")

# Gerar também uma tabela em CSV para o Excel
import csv

with open('resultados_completos.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Arquivo', 'Threads', 'Tempo (s)', 'Speedup', 'Eficiência (%)'])
    
    for t, tempo, sp, ef in zip(threads, tempo_1m, speedup_1m, eficiencia_1m):
        writer.writerow(['1 milhão', t, f'{tempo:.4f}', f'{sp:.3f}', f'{ef:.1f}'])
    
    for t, tempo, sp, ef in zip(threads, tempo_10m, speedup_10m, eficiencia_10m):
        writer.writerow(['10 milhões', t, f'{tempo:.4f}', f'{sp:.3f}', f'{ef:.1f}'])

print("✓ Tabela CSV salva: resultados_completos.csv")

# Gerar relatório rápido em TXT
with open('resultados_resumo.txt', 'w', encoding='utf-8') as f:
    f.write("="*80 + "\n")
    f.write("RESULTADOS DA ATIVIDADE 2 - SOMA PARALELA\n")
    f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
    f.write("="*80 + "\n\n")
    
    f.write("ARQUIVO 1 - 1 MILHÃO DE NÚMEROS\n")
    f.write("-"*40 + "\n")
    f.write(f"Soma total: -2596\n")
    f.write(f"Tempo serial: 0.1286s\n\n")
    f.write("Threads | Tempo (s) | Speedup | Eficiência\n")
    f.write("--------|-----------|---------|------------\n")
    for t, tempo, sp, ef in zip(threads, tempo_1m, speedup_1m, eficiencia_1m):
        f.write(f"{t:7d} | {tempo:.4f}   | {sp:.3f}   | {ef:.1f}%\n")
    
    f.write("\n" + "="*80 + "\n\n")
    
    f.write("ARQUIVO 2 - 10 MILHÕES DE NÚMEROS\n")
    f.write("-"*40 + "\n")
    f.write(f"Soma total: -269416\n")
    f.write(f"Tempo serial: 1.2068s\n\n")
    f.write("Threads | Tempo (s) | Speedup | Eficiência\n")
    f.write("--------|-----------|---------|------------\n")
    for t, tempo, sp, ef in zip(threads, tempo_10m, speedup_10m, eficiencia_10m):
        f.write(f"{t:7d} | {tempo:.4f}   | {sp:.3f}   | {ef:.1f}%\n")
    
    f.write("\n" + "="*80 + "\n")
    f.write("MELHORES RESULTADOS:\n")
    f.write(f"1 milhão: {min(tempo_1m):.4f}s com {threads[np.argmin(tempo_1m)]} threads\n")
    f.write(f"10 milhões: {min(tempo_10m):.4f}s com {threads[np.argmin(tempo_10m)]} threads\n")
    f.write("="*80)

print("✓ Resumo salvo: resultados_resumo.txt")

print("\n" + "="*60)
print("ARQUIVOS GERADOS COM SUCESSO!")
print("="*60)
print("\n📊 graficos_execucao.png - Gráficos principais")
print("📊 graficos_analise_detalhada.png - Análise detalhada")
print("📊 resultados_completos.csv - Tabela para Excel")
print("📊 resultados_resumo.txt - Resumo dos resultados")
print("\nPara abrir no Excel:")
print("1. Abra o Excel")
print("2. Vá em 'Dados' → 'De Texto/CSV'")
print("3. Selecione 'resultados_completos.csv'")
print("4. Escolha separador: vírgula")
print("="*60)

# Mostrar os gráficos na tela
plt.show()