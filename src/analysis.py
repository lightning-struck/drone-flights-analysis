import pandas as pd

def calculate_regional_stats(df):
    """Расчет статистики по регионам"""
    regional_stats = df.groupby('region').agg(
        total_flights=('duration_min', 'count'),
        total_duration_min=('duration_min', 'sum'),
        avg_duration_min=('duration_min', 'mean'),
        unique_operators=('operator', 'nunique')
    ).round(2).sort_values('total_flights', ascending=False)
    
    regional_stats['total_duration_hours'] = regional_stats['total_duration_min'] / 60
    return regional_stats

def calculate_monthly_stats(df):
    """Расчет месячной статистики"""
    df['month'] = df['date'].dt.to_period('M').astype(str)
    monthly_stats = df.groupby('month').agg(
        flights_count=('duration_min', 'count'),
        avg_duration=('duration_min', 'mean')
    ).round(2)
    return monthly_stats

def calculate_purpose_stats(df):
    """Статистика по целям полетов"""
    return df['purpose'].value_counts().reset_index()

def calculate_operator_stats(df):
    """Статистика по операторам"""
    return df['operator'].value_counts().reset_index()

def save_processed_data(df, base_path='data/processed/'):
    """Сохранение всех обработанных данных"""
    import os
    os.makedirs(base_path, exist_ok=True)
    
    # Сохраняем всю статистику
    regional_stats = calculate_regional_stats(df)
    monthly_stats = calculate_monthly_stats(df)
    purpose_stats = calculate_purpose_stats(df)
    operator_stats = calculate_operator_stats(df)
    
    # Сохраняем в CSV
    regional_stats.to_csv(f'{base_path}regional_stats.csv', encoding='utf-8-sig')
    monthly_stats.to_csv(f'{base_path}monthly_stats.csv', encoding='utf-8-sig')
    purpose_stats.to_csv(f'{base_path}purpose_stats.csv', encoding='utf-8-sig')
    operator_stats.to_csv(f'{base_path}operator_stats.csv', encoding='utf-8-sig')
    
    print(f'✅ Обработанные данные сохранены в {base_path}')
    return {
        'regional': regional_stats,
        'monthly': monthly_stats,
        'purpose': purpose_stats,
        'operator': operator_stats
    }
