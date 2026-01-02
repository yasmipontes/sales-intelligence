import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.prompt import Prompt, IntPrompt

# Configuração global
sns.set_theme(style="whitegrid")
console = Console()

class DataManager:
    """Classe responsável por carregar e tratar os dados."""
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None

    def load_data(self):
        if not os.path.exists(self.filepath):
            return False
        
        try:
            self.df = pd.read_csv(self.filepath)
            # Conversão de tipos
            self.df['Data'] = pd.to_datetime(self.df['Data'])
            # Criação de colunas auxiliares
            self.df['Mes'] = self.df['Data'].dt.strftime('%Y-%m')
            return True
        except Exception as e:
            console.print(f"[bold red]Erro ao ler CSV:[/bold red] {e}")
            return False

    def get_kpis(self):
        """Calcula indicadores chave de desempenho."""
        total_receita = self.df['Total_Vendas'].sum()
        total_vendas = self.df['Quantidade'].sum()
        ticket_medio = total_receita / len(self.df)
        top_produto = self.df.groupby('Produto')['Total_Vendas'].sum().idxmax()
        
        return {
            "receita": total_receita,
            "vendas": total_vendas,
            "ticket": ticket_medio,
            "top_prod": top_produto
        }

class Dashboard:
    """Classe responsável pela interface e gráficos."""
    def __init__(self, data_manager):
        self.dm = data_manager

    def show_header(self):
        console.clear()
        console.print(Panel.fit("[bold cyan]📈 SALES INTELLIGENCE CLI[/bold cyan]", border_style="cyan"))

    def show_kpis(self):
        kpis = self.dm.get_kpis()
        
        # Cria uma tabela bonita para os KPIs
        table = Table(title="📊 Indicadores Chave (KPIs)", show_header=True, header_style="bold magenta")
        table.add_column("Métrica", style="dim")
        table.add_column("Valor", style="bold green")

        table.add_row("💰 Receita Total", f"R$ {kpis['receita']:,.2f}")
        table.add_row("📦 Qtd. Produtos Vendidos", str(kpis['vendas']))
        table.add_row("🏷️  Ticket Médio", f"R$ {kpis['ticket']:.2f}")
        table.add_row("🏆 Produto Campeão", kpis['top_prod'])

        console.print(table)
        console.print("\n")

    def plot_vendas_produto(self):
        """Gráfico de barras: Vendas por Produto"""
        plt.figure(figsize=(10, 6))
        dados = self.dm.df.groupby('Produto')['Total_Vendas'].sum().sort_values(ascending=False)
        sns.barplot(x=dados.values, y=dados.index, palette='magma')
        plt.title('Receita Total por Produto')
        plt.xlabel('Receita (R$)')
        plt.tight_layout()
        plt.show()

    def plot_tendencia_mensal(self):
        """Gráfico de linha: Evolução Mensal"""
        plt.figure(figsize=(12, 6))
        dados = self.dm.df.groupby('Mes')['Total_Vendas'].sum()
        dados.plot(kind='line', marker='o', color='green', linewidth=2)
        plt.title('Evolução de Vendas Mensal')
        plt.ylabel('Receita (R$)')
        plt.xticks(rotation=45)
        plt.grid(True, linestyle='--')
        plt.tight_layout()
        plt.show()

    def exportar_relatorio(self):
        """Exporta um resumo simples"""
        stats = self.dm.df.describe()
        stats.to_csv("relatorio_estatistico.csv")
        console.print("[bold green]✅ Relatório 'relatorio_estatistico.csv' exportado![/bold green]")

def main():
    arquivo = 'vendas.csv'
    dm = DataManager(arquivo)
    
    # Animação de carregamento fake para dar estilo
    with console.status("[bold green]Carregando dados de IA...[/bold green]", spinner="dots"):
        sucesso = dm.load_data()
    
    if not sucesso:
        console.print("[bold red]❌ Arquivo vendas.csv não encontrado![/bold red]")
        return

    dash = Dashboard(dm)

    while True:
        dash.show_header()
        dash.show_kpis()
        
        console.print("[bold yellow]Menu de Ações:[/bold yellow]")
        console.print("1. 📊 Gráfico: Receita por Produto")
        console.print("2. 📈 Gráfico: Tendência Temporal")
        console.print("3. 💾 Exportar Relatório Estatístico")
        console.print("0. ❌ Sair")

        opcao = Prompt.ask("Escolha uma opção", choices=["1", "2", "3", "0"], default="0")

        if opcao == '1':
            console.print("Gerando gráfico...")
            dash.plot_vendas_produto()
        elif opcao == '2':
            console.print("Gerando gráfico...")
            dash.plot_tendencia_mensal()
        elif opcao == '3':
            dash.exportar_relatorio()
            Prompt.ask("Pressione Enter para continuar") 
        elif opcao == '0':
            console.print("[bold cyan]Até logo! 👋[/bold cyan]")
            break

if __name__ == "__main__":
    main()