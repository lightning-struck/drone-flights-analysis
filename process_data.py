import sys
sys.path.append('src')

from data_loader import load_data
from analysis import save_processed_data

print("=== ОБРАБОТКА И СОХРАНЕНИЕ ДАННЫХ ===")
df = load_data()

# Сохраняем все обработанные данные
results = save_processed_data(df)

print("\n=== ПРОВЕРКА СОХРАНЕННЫХ ФАЙЛОВ ===")
import os
base_path = 'data/processed/'
files = os.listdir(base_path) if os.path.exists(base_path) else []
print(f"Файлов в папке processed: {len(files)}")
for file in files:
    file_path = os.path.join(base_path, file)
    size = os.path.getsize(file_path)
    print(f"  {file} - {size} bytes")

print("\n✅ Все данные успешно обработаны и сохранены!")
