import sys
sys.path.append('src')
from data_loader import load_data
import pandas as pd

print("=== ПРОВЕРКА СТРУКТУРЫ ДАННЫХ ===")
df = load_data()

print(f"1. Размер данных: {df.shape}")
print(f"2. Колонки: {df.columns.tolist()}")
print(f"3. Типы данных:")
print(df.dtypes)

print(f"n4. Уникальные регионы ({df['region'].nunique()}):")
for i, region in enumerate(df['region'].unique(), 1):
    count = len(df[df['region'] == region])
    print(f"   {i:2d}. {region}: {count} полетов")

print(f"n5. Статистика по длительности:")
print(f"   Минимум: {df['duration_min'].min()} мин")
print(f"   Максимум: {df['duration_min'].max()} мин") 
print(f"   Среднее: {df['duration_min'].mean():.1f} мин")

print(f"n6. Диапазон дат:")
print(f"   С: {df['date'].min()}")
print(f"   По: {df['date'].max()}")

print(f"n7. Пример данных (первые 3 строки):")
print(df.head(3))

print(f"n8. Проверка на пропущенные значения:")
print(df.isnull().sum())
