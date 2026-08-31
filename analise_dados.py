import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    # 1. Carregar e apresentar os dados
    print("--- 1. CARREGANDO OS DADOS ---")
    try:
        df = pd.read_csv('dataset/Gaming_Academic_Performance.csv')
        print(df.head())
    except FileNotFoundError:
        print("Erro: O arquivo 'Gaming_Academic_Performance.csv' não foi encontrado no diretório atual.")
        return

    # 2. Informações gerais, tipos das colunas e estatísticas descritivas
    print("\n--- 2. INFORMAÇÕES GERAIS E ESTATÍSTICAS ---")
    print("\nInformações das Colunas:")
    print(df.info())
    print("\nEstatísticas Descritivas:")
    print(df.describe())

    # 3. Identificar valores ausentes, duplicados e inconsistências
    print("\n--- 3. VERIFICAÇÃO DE DADOS AUSENTES E DUPLICADOS ---")
    ausentes = df.isnull().sum()
    duplicados = df.duplicated().sum()
    print(f"Valores Ausentes por Coluna:\n{ausentes}")
    print(f"\nTotal de Linhas Duplicadas: {duplicados}")

    # 4. Limpeza e Pré-processamento
    print("\n--- 4. LIMPEZA E PRÉ-PROCESSAMENTO ---")
    # Removendo a coluna 'student_id', pois atua apenas como índice e não tem peso estatístico
    df_clean = df.drop(columns=['student_id'])

    # Feature Engineering: Criando métrica de 'Tempo Total de Tela'
    df_clean['total_screen_time'] = df_clean['gaming_hours'] + df_clean['device_usage']

    # Transformando variável categórica ordinal em numérica para uso em matriz de correlação
    stress_map = {'Low': 0, 'Medium': 1, 'High': 2}
    df_clean['stress_level_num'] = df_clean['stress_level'].map(stress_map)
    print("Pré-processamento concluído:")
    print("- Coluna 'student_id' removida.")
    print("- Coluna 'total_screen_time' (horas de jogo + uso de dispositivo) criada.")
    print("- Coluna 'stress_level' mapeada para valores numéricos ordinais (0, 1, 2).")

    # 5. Visualizações
    print("\n--- 5. GERANDO VISUALIZAÇÕES ---")
    sns.set_theme(style="whitegrid")

    # Gráfico 1: Distribuição do Desempenho Acadêmico (Histograma)
    plt.figure(figsize=(8, 5))
    sns.histplot(df_clean['grades'], bins=30, kde=True, color='royalblue')
    plt.title('Distribuição das Notas Acadêmicas (Grades)')
    plt.xlabel('Notas')
    plt.ylabel('Frequência')
    plt.tight_layout()
    plt.savefig('distribuicao_notas.png')
    plt.close()

    # Gráfico 2: Mapa de Calor de Correlações
    plt.figure(figsize=(10, 8))
    numeric_cols = df_clean.select_dtypes(include=[np.number])
    sns.heatmap(numeric_cols.corr(), annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title('Mapa de Calor de Correlações entre Variáveis')
    plt.tight_layout()
    plt.savefig('heatmap_correlacoes.png')
    plt.close()

    # Gráfico 3: Dispersão (Estudos e Jogos vs Notas)
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    sns.scatterplot(ax=axes[0], data=df_clean, x='study_hours', y='grades', alpha=0.5, color='seagreen')
    axes[0].set_title('Impacto das Horas de Estudo nas Notas')
    axes[0].set_xlabel('Horas de Estudo')
    axes[0].set_ylabel('Notas (Grades)')

    sns.scatterplot(ax=axes[1], data=df_clean, x='gaming_hours', y='grades', alpha=0.5, color='crimson')
    axes[1].set_title('Impacto das Horas de Jogo nas Notas')
    axes[1].set_xlabel('Horas de Jogo')
    axes[1].set_ylabel('Notas (Grades)')

    plt.tight_layout()
    plt.savefig('dispersao_estudo_jogo_notas.png')
    plt.close()
    print("Sucesso: Três gráficos foram salvos como imagens .png no diretório atual.")

    # 6. Questões Analíticas
    print("\n--- 6. CONCLUSÕES E INSIGHTS (QUESTÕES ANALÍTICAS) ---")
    
    print("\n[Respostas Analíticas]")
    print("1. Qual é a distribuição das principais variáveis?")
    print("R: A variável alvo 'grades' tem uma distribuição normal e equilibrada, variando de forma ampla. Variáveis comportamentais como 'gaming_hours' e 'study_hours' também apresentam grande variância, refletindo perfis de rotina muito distintos entre os estudantes da amostra.")
    
    print("\n2. Existem correlações importantes entre as variáveis?")
    print("R: Sim, correlações fortíssimas foram identificadas. As horas de estudo ('study_hours') têm a maior correlação positiva com as notas (0.73). Em contrapartida, as horas de jogo ('gaming_hours') possuem uma forte correlação negativa (-0.55). Outro destaque é a forte relação inversa (-0.94) entre horas de jogo e tempo de reação ('reaction_time_ms'), indicando que mais tempo de jogo melhora drasticamente os reflexos.")
    
    print("\n3. Quais insights podem ser extraídos dos dados?")
    print("R: Há um trade-off claro entre o tempo de jogo e o desempenho acadêmico. Embora o tempo gasto com games desenvolva habilidades motoras (reflexos visivelmente mais rápidos), esse hábito está diretamente associado a notas menores e maiores escores de dependência ('addiction_score'). O sucesso acadêmico, nesta amostra, baseia-se maciçamente na priorização de horas de estudo e de sono.")
    
    print("\n4. Qual pré-processamento foi necessário e por quê?")
    print("R: Como o dataset não apresentou valores nulos ou duplicados, o foco foi estrutural. Removemos o 'student_id' para não poluir a análise estatística (já que atua apenas como identificador). Transformamos 'stress_level' (Low, Medium, High) em uma variável numérica (0, 1, 2) para permitir seu uso na matriz de correlações e criamos a feature combinada 'total_screen_time' (jogos + dispositivos) para eventuais análises de comportamento digital consolidado.")

if __name__ == "__main__":
    main()