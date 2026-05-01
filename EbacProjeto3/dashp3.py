from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import pandas as pd

df = pd.read_csv ('ecommerce_estatistica.csv')
print(df.head().to_string())

lista_genero = df['Gênero'].unique()
options = [{'label': Genero, 'value': Genero} for Genero in lista_genero]

top_titulos = df['Título'].value_counts().head(10).index
filtro_df = df[df['Título'].isin(top_titulos)]

def cria_graficos(selecao_lista_genero):
    filtro_df = df[df['Gênero'].isin(selecao_lista_genero)]

    fig1 = px.bar(filtro_df, x="Qtd_Vendidos_Cod", y="Preço", color="Gênero", barmode="group",  color_discrete_sequence=px.colors.qualitative.Bold)
    fig1.update_layout(
        title='Quantidade de Vendas por Gênero e Preço',
        xaxis_title="Qtd_Vendidos",
        yaxis_title='Preço',
        legend_title='Gênero',
        plot_bgcolor='rgb(222,255,253, 1)',
        paper_bgcolor='rgba(186, 245, 241, 1)'
    )
    fig2 = px.scatter_3d(filtro_df, x='Preço' , y='Nota', z='Qtd_Vendidos_Cod', color='Gênero', hover_data='Título')
    fig2.update_layout(
        title='Top 10 produtos: Preço vs Nota vs Quantidade de vendas',
        scene=dict(
            xaxis_title='Preço',
            yaxis_title='Nota',
            zaxis_title='Quantidade de Vendas',
        )
    )
    return fig1, fig2
def cria_app():
    app = Dash(__name__)

    app.layout = html.Div([
        html.H1("Dashboard Interativo"),
        html.Br(),
        html.H2('Grafico de Vendas por Gênero e Preço'),
        dcc.Checklist(
            id='selecao_lista_genero',
            options=options,
            value=[lista_genero[0]],
        ),
        dcc.Graph(id='grafico_barra'),
        dcc.Graph(id='grafico_3d'),
    ])
    return app

if __name__ == '__main__':
    app = cria_app()
    @app.callback(
        [
        Output('grafico_barra', 'figure'),
        Output('grafico_3d', 'figure')
        ],
        [
        Input('selecao_lista_genero', 'value')
        ]
    )
    def atualizar_grafico(selecao_lista_genero):
        fig1, fig2 = cria_graficos(selecao_lista_genero)
        return [fig1, fig2]
    app.run(debug=True, port=8050)