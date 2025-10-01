import sys
sys.path.append('src')

from data_loader import load_data
from analysis import calculate_regional_stats, calculate_monthly_stats, calculate_purpose_stats

print("=== ЗАГРУЗКА ДАННЫХ ===")
df = load_data()

print("\n=== СТАТИСТИКА ПО РЕГИОНАМ ===")
regional_stats = calculate_regional_stats(df)
print(f'Всего регионов: {len(regional_stats)}')
print('ТОП-5 регионов по количеству полетов:')
print(regional_stats.head(5))

print("\n=== МЕСЯЧНАЯ СТАТИСТИКА ===")
monthly_stats = calculate_monthly_stats(df)
print('Статистика по месяцам:')
print(monthly_stats.head())

print("\n=== СТАТИСТИКА ПО ЦЕЛЯМ ПОЛЕТОВ ===")
purpose_stats = calculate_purpose_stats(df)
print('Распределение по целям:')
print(purpose_stats.head())

print("\n=== ОБЩАЯ СТАТИСТИКА ===")
print(f'Всего полетов: {regional_stats["total_flights"].sum()}')
print(f'Общая длительность: {regional_stats["total_duration_hours"].sum():.1f} часов')
print(f'Средняя длительность полета: {regional_stats["avg_duration_min"].mean():.1f} минут')
