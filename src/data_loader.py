# src/data_loader.py
import pandas as pd
import numpy as np
import os

def generate_mock_data():
    
    print(f"=== СОЗДАНИЕ ТЕСТОВЫХ ДАННЫХ ===")
    
   
    regions = [
        'Московская область', 'Республика Татарстан', 'Краснодарский край',
        'Новосибирская область', 'Свердловская область', 'Ленинградская область', 
        'Республика Башкортостан', 'Самарская область', 'Ростовская область',
        'Челябинская область', 'Пермский край', 'Воронежская область',
        'Омская область', 'Республика Дагестан', 'Волгоградская область'
    ]
    
    operators = ['Почта России', 'Геоскан', 'Аэромакс', 'Агродрон', 'Росатом']
    purposes = ['логистика', 'съемка', 'сельское хозяйство', 'инспекция', 'мониторинг']
    
    # Создаем данные
    data = []
    num_flights = 10000
    
    for i in range(num_flights):
        data.append({
            'date': pd.Timestamp('2023-{:02d}-{:02d}'.format(
                np.random.randint(1, 13), 
                np.random.randint(1, 28)
            )),
            'region': np.random.choice(regions),
            'duration_min': np.random.randint(5, 180),
            'operator': np.random.choice(operators),
            'purpose': np.random.choice(purposes)
        })
    
    df = pd.DataFrame(data)
    
    # Сохраняем
    os.makedirs('data/raw', exist_ok=True)
    df.to_csv('data/raw/rosaviacion_data.csv', index=False, encoding='utf-8')
    
    print(f" Создано: {len(df)} записей")
    print(f" Регионов: {df['region'].nunique()}")
    print(f" Список регионов:", df['region'].unique().tolist())
    
    return df

def load_data():
    
    file_path = 'data/raw/rosaviacion_data.csv'
    
    if os.path.exists(file_path):
        try:
            df = pd.read_csv(file_path, parse_dates=['date'])
            print(f" Данные загружены из {file_path}")
            print(f"   Размер: {df.shape}, Регионов: {df['region'].nunique()}")
            return df
        except:
            print(" Ошибка при загрузке, создаем новые данные...")
            return generate_mock_data()
    else:
        print(" Файл с данными не найден, создаем тестовые данные...")
        return generate_mock_data()

if __name__ == "__main__":
    load_data()
