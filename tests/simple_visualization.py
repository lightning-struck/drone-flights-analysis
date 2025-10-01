import sys
sys.path.append('src')
import pandas as pd
import matplotlib.pyplot as plt

from data_loader import load_data
from analysis import calculate_regional_stats

# Загружаем данные
df = load_data()

# Считаем статистику
stats = calculate_regional_stats(df)

# Создаем простой график
plt.figure(figsize=(12, 6))
stats.head(10)['total_flights'].plot(kind='bar', color='skyblue')
plt.title('ТОП-10 регионов по количеству полетов')
plt.xlabel('Регион')
plt.ylabel('Количество полетов')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

# Сохраняем график
plt.savefig('reports/figures/top_regions.png', dpi=300, bbox_inches='tight')
print("График сохранен в reports/figures/top_regions.png")

# Показываем статистику
print("\nТОП-5 регионов:")
print(stats.head(5))
