# 📈 Sales Intelligence CLI

## 💼 Sobre o Projeto
Uma ferramenta de **Business Intelligence (BI)** via terminal desenvolvida em Python. O sistema ingere dados brutos de vendas (`csv`), processa métricas financeiras e gera visualizações estratégicas para tomada de decisão.

Diferente de scripts simples, este projeto utiliza **Orientação a Objetos (OOP)** e uma interface rica no terminal (TUI) para apresentar KPIs em tempo real.

## 🚀 Funcionalidades
* **Dashboard Executivo:** Exibição de KPIs (Receita Total, Ticket Médio, Top Produto) diretamente no console com formatação visual.
* **Análise Temporal:** Gráficos de tendência mensal para identificar sazonalidade.
* **Performance de Produto:** Comparativo de receita por categoria.
* **Exportação de Relatórios:** Gera insights automáticos baseados nos dados processados.

## 🛠 Stack Tecnológico
* **Python 3.10+** (Estrutura OOP)
* **Pandas:** Engine de processamento de dados vetorial.
* **Rich:** Biblioteca para construção de interfaces modernas no terminal (Tabelas, Painéis, Cores).
* **Seaborn/Matplotlib:** Visualização de dados.

## ⚙️ Como Executar
```bash
# Instale as dependências
pip install -r requirements.txt

# Execute a inteligência de vendas
python main.py