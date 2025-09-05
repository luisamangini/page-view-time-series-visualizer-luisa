import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv(
    'fcc-forum-pageviews.csv',
    parse_dates=['date'],
    index_col='date'
)

#importei o dataframe,depois usei parse_dates pra pedir pro pandas parsear a coluna 'date' pra dados automaticamente,
#assim, não vira string. usei a index_col para transformar a coluna 'date' em indíce do dataframe 

# Clean data
lower = df['value'].quantile(0.025)
upper = df['value'].quantile(0.975) 
df = df[(df['value'] >= lower) & (df['value'] <= upper)]

#aqui eu defini os valores e limpei o dataframe 

def draw_line_plot():
    # Draw line plot
    df_plot = df.copy()

    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df_plot.index, df_plot['value'], color='red')

    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    #aqui eu crio a figura, colocando o título, definindo o eixo x e o y. defino também o tamanho dela. 






    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy()

    df_bar['year'] =  df_bar.index.year
    df_bar['month'] = df_bar.index.month

#aqui eu criei colunas por meio do indice 

    df_grouped = df_bar.groupby(['year', 'month'])['value'].mean()

#cria a média da page views

    df_pivot = df_grouped.unstack(level='month')

#esse daqui pivota e tranforma uma tabela com linhas= anos e colunas= meses. 

    # Draw bar plot
    fig, ax = plt.subplots(figsize=(10, 6))
    df_pivot.plot(kind='bar', ax=ax)

    ax.set_xlabel("Years")
    ax.set_ylabel("Average Page Views")

    month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

    month_labels_full = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]
    ax.legend(title="Months", labels=month_labels_full)

#informações pra desenhar o gráfico. ]


    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    sns.boxplot(x='month', y='value', data=df_box, order=order, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')








    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
