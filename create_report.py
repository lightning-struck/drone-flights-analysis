import sys
sys.path.append('src')
import pandas as pd
from data_loader import load_data
from analysis import calculate_regional_stats

def create_summary_report(df, save_path='data/processed/summary_report.txt'):
    """Создание текстового отчета с общей статистикой"""
    stats = calculate_regional_stats(df)
    
    with open(save_path, 'w', encoding='utf-8') as f:
        f.write("ОТЧЕТ ПО ПОЛЕТАМ БЕСПИЛОТНИКОВ РФ\n")
        f.write("=" * 50 + "\n\n")
        
        f.write(f"Общее количество полетов: {stats['total_flights'].sum()}\n")
        f.write(f"Общая длительность полетов: {stats['total_duration_hours'].sum():.1f} часов\n")
        f.write(f"Средняя длительность полета: {stats['avg_duration_min'].mean():.1f} минут\n\n")
        
        f.write("ТОП-5 регионов по количеству полетов:\n")
        for i, (region, row) in enumerate(stats.head(5).iterrows(), 1):
            f.write(f"{i}. {region}: {row['total_flights']} полетов\n")
        
        f.write(f"\nВсего регионов с активностью: {len(stats)}\n")
        f.write(f"Дата генерации отчета: {pd.Timestamp.now()}\n")
    
    print(f'✅ Отчет сохранен в {save_path}')

# Запускаем создание отчета
df = load_data()
create_summary_report(df)
