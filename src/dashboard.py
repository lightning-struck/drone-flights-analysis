# src/dashboard.py
import dash
from dash import dcc, html, Input, Output, dash_table
import plotly.express as px
import pandas as pd
import sys
import os

# Добавляем путь для импорта наших модулей
sys.path.append(os.path.dirname(__file__))
from data_loader import load_data
from analysis import calculate_regional_stats, calculate_monthly_stats, calculate_purpose_stats

print("=== ЗАГРУЗКА ДАНШБОРДА ===")

# Загружаем данные
df = load_data()

# Проверяем что данные не пустые
if df.empty:
    print(" ДАННЫЕ ПУСТЫЕ! Создаем экстренные данные...")
    # Создаем минимальные данные на лету
    data = []
    regions = ['Московская область', 'Республика Татарстан', 'Краснодарский край']
    for i in range(100):
        for region in regions:
            data.append({
                'date': pd.Timestamp('2023-01-01'),
                'region': region,
                'duration_min': 30,
                'operator': 'Тестовый оператор',
                'purpose': 'тест'
            })
    df = pd.DataFrame(data)

print(f" Данные готовы: {len(df)} записей, {df['region'].nunique()} регионов")

# Считаем статистику
regional_stats = calculate_regional_stats(df)
monthly_stats = calculate_monthly_stats(df) 
purpose_stats = calculate_purpose_stats(df)

print(f" Статистика рассчитана: {len(regional_stats)} регионов")

# Создаем Dash приложение
app = dash.Dash(__name__)

# Функция для создания карточек статистики
def create_stat_cards(stats):
    total_flights = stats['total_flights'].sum()
    total_hours = stats['total_duration_hours'].sum()
    avg_duration = stats['avg_duration_min'].mean()
    regions_count = len(stats)
    
    return html.Div([
        html.Div([
            html.H3(f"{total_flights:,}", style={'color': '#3498db', 'margin': '0', 'fontSize': '24px'}),
            html.P("Всего полетов", style={'margin': '0', 'fontSize': '14px'})
        ], style={'background': 'white', 'padding': '20px', 'borderRadius': '10px', 
                 'boxShadow': '0 2px 10px rgba(0,0,0,0.1)', 'textAlign': 'center', 
                 'minWidth': '150px'}),
        
        html.Div([
            html.H3(f"{total_hours:.1f}", style={'color': '#e74c3c', 'margin': '0', 'fontSize': '24px'}),
            html.P("Часов налета", style={'margin': '0', 'fontSize': '14px'})
        ], style={'background': 'white', 'padding': '20px', 'borderRadius': '10px', 
                 'boxShadow': '0 2px 10px rgba(0,0,0,0.1)', 'textAlign': 'center', 
                 'minWidth': '150px'}),
        
        html.Div([
            html.H3(f"{avg_duration:.1f}", style={'color': '#27ae60', 'margin': '0', 'fontSize': '24px'}),
            html.P("Средняя длительность (мин)", style={'margin': '0', 'fontSize': '14px'})
        ], style={'background': 'white', 'padding': '20px', 'borderRadius': '10px', 
                 'boxShadow': '0 2px 10px rgba(0,0,0,0.1)', 'textAlign': 'center', 
                 'minWidth': '150px'}),
        
        html.Div([
            html.H3(f"{regions_count}", style={'color': '#f39c12', 'margin': '0', 'fontSize': '24px'}),
            html.P("Регионов с активностью", style={'margin': '0', 'fontSize': '14px'})
        ], style={'background': 'white', 'padding': '20px', 'borderRadius': '10px', 
                 'boxShadow': '0 2px 10px rgba(0,0,0,0.1)', 'textAlign': 'center', 
                 'minWidth': '150px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-around', 'margin': '20px 0', 'gap': '10px'})

# Создаем начальные графики
def create_initial_figures(stats, monthly, purpose, full_df):
    # ТОП-10 регионов
    top_regions_fig = px.bar(
        stats.head(10).reset_index(),
        x='region', y='total_flights',
        title='ТОП-10 регионов по количеству полетов',
        labels={'total_flights': 'Количество полетов', 'region': 'Регион'}
    ).update_layout(height=400)
    
    # Динамика по месяцам
    monthly_fig = px.line(
        monthly.reset_index(),
        x='month', y='flights_count',
        title='Динамика полетов по месяцам',
        labels={'flights_count': 'Количество полетов', 'month': 'Месяц'}
    ).update_layout(height=400)
    
    # Цели полетов
    purpose_fig = px.pie(
        purpose,
        values='count', names='purpose',
        title='Распределение по целям полетов'
    ).update_layout(height=400)
    
    # Длительность полетов
    duration_fig = px.histogram(
        full_df, x='duration_min',
        title='Распределение длительности полетов',
        labels={'duration_min': 'Длительность (минуты)'},
        nbins=20
    ).update_layout(height=400)
    
    return top_regions_fig, monthly_fig, purpose_fig, duration_fig

# Создаем начальные графики
initial_top_regions, initial_monthly, initial_purpose, initial_duration = create_initial_figures(
    regional_stats, monthly_stats, purpose_stats, df
)

# Создаем таблицу
stats_table = dash_table.DataTable(
    data=regional_stats.reset_index().to_dict('records'),
    columns=[{'name': col, 'id': col} for col in regional_stats.reset_index().columns],
    style_cell={'textAlign': 'left', 'padding': '10px', 'fontFamily': 'Arial'},
    style_header={'backgroundColor': '#34495e', 'color': 'white', 'fontWeight': 'bold'},
    style_data={'backgroundColor': 'white', 'color': 'black'},
    page_size=10,
    style_table={'overflowX': 'auto'}
)

# Лейаут дашборда
app.layout = html.Div([
    html.H1(" Анализ полетов беспилотников РФ", 
            style={'textAlign': 'center', 'color': '#2c3e50', 'marginBottom': '30px'}),
    
    # Карточки статистики
    html.Div(id='stats-cards', children=create_stat_cards(regional_stats)),
    
    # Выбор региона
    html.Div([
        html.Label("Выберите регион для детализации:", 
                  style={'fontWeight': 'bold', 'fontSize': '16px', 'marginBottom': '10px'}),
        dcc.Dropdown(
            id='region-selector',
            options=[{'label': region, 'value': region} for region in regional_stats.index],
            value=regional_stats.index[0],
            style={'width': '50%', 'margin': '10px 0'}
        )
    ], style={'margin': '20px'}),
    
    # Графики
    html.Div([
        html.Div([
            dcc.Graph(id='top-regions-chart', figure=initial_top_regions),
            dcc.Graph(id='monthly-trend-chart', figure=initial_monthly)
        ], style={'width': '48%', 'display': 'inline-block', 'verticalAlign': 'top'}),
        
        html.Div([
            dcc.Graph(id='purpose-pie-chart', figure=initial_purpose),
            dcc.Graph(id='duration-histogram', figure=initial_duration)
        ], style={'width': '48%', 'display': 'inline-block', 'verticalAlign': 'top', 'float': 'right'})
    ]),
    
    # Таблица
    html.Div([
        html.H3("Статистика по регионам", style={'marginBottom': '15px'}),
        html.Div(id='regional-stats-table', children=stats_table)
    ], style={'margin': '20px', 'clear': 'both', 'marginTop': '30px'})
], style={'padding': '20px', 'backgroundColor': '#f8f9fa', 'minHeight': '100vh'})

# Callback для обновления графиков
@app.callback(
    [Output('top-regions-chart', 'figure'),
     Output('monthly-trend-chart', 'figure'),
     Output('purpose-pie-chart', 'figure'),
     Output('duration-histogram', 'figure')],
    [Input('region-selector', 'value')]
)
def update_all_charts(selected_region):
    print(f"Выбран регион: {selected_region}")
    
    try:
        # Фильтруем данные по региону
        region_df = df[df['region'] == selected_region]
        
        # 1. ТОП операторов в регионе
        region_operators = region_df['operator'].value_counts().head(10).reset_index()
        top_regions_fig = px.bar(
            region_operators,
            x='operator', y='count',
            title=f'ТОП операторов в {selected_region}',
            labels={'count': 'Количество полетов', 'operator': 'Оператор'}
        ).update_layout(height=400)
        
        # 2. Динамика по месяцам
        region_monthly = region_df.groupby(region_df['date'].dt.to_period('M').astype(str)).agg(
            flights_count=('duration_min', 'count')
        ).reindex(monthly_stats.index, fill_value=0)
        
        monthly_fig = px.line(
            region_monthly.reset_index(),
            x='date', y='flights_count',
            title=f'Динамика полетов в {selected_region}',
            labels={'flights_count': 'Количество полетов', 'date': 'Месяц'}
        ).update_layout(height=400)
        
        # 3. Цели полетов
        region_purpose = region_df['purpose'].value_counts().reset_index()
        purpose_fig = px.pie(
            region_purpose,
            values='count', names='purpose',
            title=f'Цели полетов в {selected_region}'
        ).update_layout(height=400)
        
        # 4. Длительность полетов
        duration_fig = px.histogram(
            region_df, x='duration_min',
            title=f'Длительность полетов в {selected_region}',
            labels={'duration_min': 'Длительность (минуты)'},
            nbins=20
        ).update_layout(height=400)
        
        return top_regions_fig, monthly_fig, purpose_fig, duration_fig
        
    except Exception as e:
        print(f"Ошибка: {e}")
        return initial_top_regions, initial_monthly, initial_purpose, initial_duration

if __name__ == '__main__':
    print(" Дашборд запускается...")
    print(" Откройте в браузере: http://127.0.0.1:8050")
    app.run(debug=True, host='127.0.0.1', port=8050)
