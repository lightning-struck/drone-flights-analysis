# check_data.py
import pandas as pd
import os

print("Проверка данных...")

# Проверяем существует ли файл
file_path = "data/raw/rosaviacion_data.csv"
if os.path.exists(file_path):
    print("✅ Файл с данными найден!")
    
    # Пробуем прочитать файл
    try:
        df = pd.read_csv(file_path)
        print(f"✅ Данные успешно прочитаны!")
        print(f"   Размер данных: {df.shape}")
        print(f"   Колонки: {list(df.columns)}")
        print("\nПервые 3 строки:")
        print(df.head(3))
        
    except Exception as e:
        print(f"❌ Ошибка при чтении файла: {e}")
        
else:
    print("❌ Файл с данными не найден!")
    print("Запусти генерацию данных снова:")
    print("python src/data_loader.py")