import sys
sys.path.append('src')

try:
    from data_loader import load_data
    df = load_data()
    print('✅ Данные загружены успешно!')
    print(f'Размер данных: {df.shape}')
    print('Колонки:', list(df.columns))
    print('\nПервые 2 строки:')
    print(df.head(2))
except Exception as e:
    print(f'❌ Ошибка: {e}')
