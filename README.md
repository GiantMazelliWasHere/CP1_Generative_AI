# Checkpoint 1 - Análise de Dados: Desempenho Acadêmico e Jogos

Este projeto contém uma análise exploratória de dados baseada no dataset `Gaming_Academic_Performance.csv`, desenvolvida como parte da entrega do Checkpoint 1 (Python, NumPy, Pandas, Matplotlib, Seaborn).

**Link do dataset**: https://www.kaggle.com/datasets/aiexplorer77/gaming-vs-academic-performance

## 📌 Objetivo do Projeto
Carregar, limpar e analisar dados relacionados à rotina de estudantes (horas de estudo, horas de jogo, sono, etc.) para extrair insights sobre os impactos comportamentais no desempenho acadêmico (notas).

## 🛠️ Pré-requisitos
Para executar o projeto, certifique-se de ter o Python instalado (versão 3.8+ recomendada) e instale as bibliotecas necessárias utilizando o comando abaixo:
```bash
pip install pandas numpy matplotlib seaborn
```

## 🚀 Como Executar
1. Certifique-se de que o script `analise_dados.py` está na raiz do seu projeto.
2. Crie uma pasta chamada `dataset` no mesmo local do script e coloque o arquivo `Gaming_Academic_Performance.csv` dentro dela.
3. Abra o terminal na pasta do projeto e execute:
```bash
python analise_dados.py
```
4. O script irá imprimir toda a análise descritiva e as respostas às questões de negócio no terminal.
5. Três gráficos analíticos serão salvos automaticamente como arquivos `.png` na mesma pasta do script.

## 🗂️ Estrutura do Repositório
* `analise_dados.py`: Código-fonte da aplicação com a análise completa e comandos `print()`.
* `dataset/Gaming_Academic_Performance.csv`: Base de dados utilizada, localizada dentro da pasta "dataset".
* `README.md`: Instruções e documentação do projeto.
* Gráficos gerados (`distribuicao_notas.png`, `heatmap_correlacoes.png`, `dispersao_estudo_jogo_notas.png`).

**Link do repositório Git**: https://github.com/GiantMazelliWasHere/CP1_Generative_AI