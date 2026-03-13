#!/usr/bin/env python3
"""
Sistema completo para análise de soma paralela de números
Atividade 2 - Avaliar o desempenho da soma de valores em paralelo
"""

import os
import sys

def check_dependencies():
    """Verifica dependências necessárias"""
    try:
        import pandas
        import matplotlib
        import openpyxl
        print("✓ Todas as dependências estão instaladas")
        return True
    except ImportError as e:
        print(f"✗ Dependência faltando: {e}")
        print("\nInstale as dependências com:")
        print("pip install pandas matplotlib openpyxl")
        return False

def main():
    print("="*80)
    print("SISTEMA DE ANÁLISE DE SOMA PARALELA")
    print("="*80)
    
    # Verificar dependências
    if not check_dependencies():
        sys.exit(1)
    
    print("\nOpções disponíveis:")
    print("1. Executar apenas solução serial")
    print("2. Executar experimentos paralelos")
    print("3. Gerar relatório completo (recomendado)")
    print("4. Sair")
    
    choice = input("\nEscolha uma opção (1-4): ").strip()
    
    if choice == '1':
        print("\n" + "="*60)
        print("EXECUTANDO SOLUÇÃO SERIAL")
        print("="*60)
        from serial_sum import main as serial_main
        serial_main()
    
    elif choice == '2':
        print("\n" + "="*60)
        print("EXECUTANDO EXPERIMENTOS PARALELOS")
        print("="*60)
        from parallel_sum import run_experiments
        run_experiments()
    
    elif choice == '3':
        print("\n" + "="*60)
        print("GERANDO RELATÓRIO COMPLETO")
        print("="*60)
        
        # Verificar se arquivos existem
        if not os.path.exists('numero1.txt') or not os.path.exists('numero2.txt'):
            print("\nArquivos de dados não encontrados!")
            print("Gerando arquivos automaticamente...")
            from parallel_sum import generate_numbers_file
            generate_numbers_file('numero1.txt', 1_000_000)
            generate_numbers_file('numero2.txt', 10_000_000)
        
        # Executar experimentos
        print("\nExecutando experimentos...")
        from parallel_sum import run_experiments
        results = run_experiments()
        
        # Gerar relatório
        print("\nGerando relatório e gráficos...")
        from generate_report import create_excel_report, create_graphs, generate_report
        import pandas as pd
        
        df = create_excel_report(results)
        create_graphs(results)
        generate_report(df)
        
        print("\n" + "="*60)
        print("RELATÓRIO GERADO COM SUCESSO!")
        print("="*60)
    
    elif choice == '4':
        print("\nSaindo...")
        sys.exit(0)
    
    else:
        print("\nOpção inválida!")

if __name__ == "__main__":
    main()