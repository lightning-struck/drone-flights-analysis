# config/settings.py
# Конфигурационные настройки проекта

# Пути к данным
DATA_PATHS = {
    'raw': 'data/raw/rosaviacion_data.csv',
    'processed': {
        'regional': 'data/processed/regional_stats.csv',
        'monthly': 'data/processed/monthly_stats.csv', 
        'purpose': 'data/processed/purpose_stats.csv',
        'operator': 'data/processed/operator_stats.csv',
        'summary': 'data/processed/summary_report.txt'
    },
    'reports': 'reports/figures/'
}

# Настройки генерации данных
GENERATION_SETTINGS = {
    'num_flights': 10000,
    'seed': 42,
    'regions': [
        'Московская область', 'Республика Татарстан', 'Краснодарский край',
        'Новосибирская область', 'Свердловская область', 'Ленинградская область',
        'Республика Башкортостан', 'Самарская область', 'Ростовская область'
    ],
    'operators': [
        'Почта России', 'Геоскан', 'Аэромакс', 'Агродрон', 'Росатом',
        'Частное лицо', 'СберАвиа', 'Газпром авиа'
    ],
    'purposes': [
        'логистика', 'съемка', 'сельское хозяйство', 'инспекция',
        'научные исследования', 'мониторинг', 'поисковые работы'
    ]
}

# Настройки визуализации
VISUALIZATION_SETTINGS = {
    'default_figsize': (12, 6),
    'colors': {
        'primary': '#1f77b4',
        'secondary': '#ff7f0e', 
        'tertiary': '#2ca02c'
    },
    'dpi': 300
}

# Настройки анализа
ANALYSIS_SETTINGS = {
    'top_regions_count': 10,
    'date_format': '%Y-%m-%d'
}
