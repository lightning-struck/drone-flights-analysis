# Функции для визуализации

import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns

def create_regional_map(regional_stats, title="Количество полетов по регионам РФ"):
    """Создание карты регионов"""
    # Упрощенная версия - вместо карты столбчатая диаграмма
    fig = px.bar(regional_stats.head(15),
                 x=regional_stats.head(15).index,
                 y='total_flights',
                 title=title)
    return fig

def create_top_regions_chart(regional_stats, n=10):
    """ТОП-N регионов по полетам"""
    fig = px.bar(regional_stats.head(n),
                 x=regional_stats.head(n).index,
                 y='total_flights',
                 title=f'ТОП-{n} регионов по количеству полетов')
    return fig

def create_monthly_trend_chart(monthly_stats):
    """График динамики по месяцам"""
    fig = px.line(monthly_stats, 
                 y='flights_count', 
                 title='Динамика количества полетов по месяцам')
    return fig