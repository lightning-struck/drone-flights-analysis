import sys
sys.path.append('src')

from data_loader import load_data
from analysis import calculate_regional_stats

# Загружаем данные
df = load_data()

# Считаем статистику
stats = calculate_regional_stats(df)

print('=== СТАТИСТИКА ПО РЕГИОНАМ ===')
print(f'Всего регионов: {len(stats)}')
print('ТОП-5 регионов по количеству полетов:')
print(stats.head(5))

print('n=== ОБЩАЯ СТАТИСТИКА ===')
print(f'Всего полетов: {stats["total_flights"].sum()}')
print(f'Общая длительность: {stats["total_duration_hours"].sum():.1f} часов')
