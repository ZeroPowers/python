import random
import csv
import pandas as pd
from datetime import datetime, timedelta

#generate surrogate energy consumption data
def generate_energy_data():
    mark1 = random.choices([100, 110, 120], weights=[0.3, 0.4, 0.3])[0]
    mark2 = random.choices([90, 115], weights=[0.1, 0.9])[0]
    mark3 = random.choices([90, 110, 125], weights=[0.2, 0.7, 0.1])[0]
    return mark1, mark2, mark3

# Generate data for the entire 2023 year, excluding Saturdays and Sundays
start_date = datetime(2023, 1, 1)
end_date = datetime(2023, 12, 31)
current_date = start_date

with open('energy_consumption.csv', 'w', newline='') as csvfile:
    fieldnames = ['date', 'day', 'day_in_week', 'day_name', 'month', 'month_name', 'mark_1', 'mark_2', 'mark_3']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    while current_date <= end_date:
        if current_date.weekday() < 5:  # Exclude Saturday and Sunday
            day_data = {
                'date': current_date.strftime('%Y-%m-%d'),
                'day': current_date.day,
                'day_in_week': current_date.weekday() + 1,
                'day_name': current_date.strftime('%A'),
                'month': current_date.month,
                'month_name': current_date.strftime('%B')
            }
            mark1, mark2, mark3 = generate_energy_data()
            day_data.update({'mark_1': mark1, 'mark_2': mark2, 'mark_3': mark3})
            writer.writerow(day_data)

        current_date += timedelta(days=1)

# Read the CSV file and export to Excel
df = pd.read_csv('energy_consumption.csv')
excel_writer = pd.ExcelWriter('energy_consumption_data.xlsx', engine='xlsxwriter')

for engine_type in ['mark_1', 'mark_2', 'mark_3']:
    sheet_name = f'{engine_type.capitalize()} Data'
    df_engine = df[['date', 'day', 'day_in_week', 'day_name', 'month', 'month_name', engine_type]]
    df_engine.rename(columns={engine_type: 'energy_consumption'}, inplace=True)
    df_engine.to_excel(excel_writer, sheet_name=sheet_name, index=False)
    
    # Add Min, Average, Max rows
    last_row = len(df_engine) + 2
    excel_writer.sheets[sheet_name].write(f'A{last_row}', 'Min:')
    excel_writer.sheets[sheet_name].write(f'B{last_row}', f'=MIN(C2:C{last_row - 1})')
    excel_writer.sheets[sheet_name].write(f'A{last_row + 1}', 'Average:')
    excel_writer.sheets[sheet_name].write(f'B{last_row + 1}', f'=AVERAGE(C2:C{last_row - 1})')
    excel_writer.sheets[sheet_name].write(f'A{last_row + 2}', 'Max:')
    excel_writer.sheets[sheet_name].write(f'B{last_row + 2}', f'=MAX(C2:C{last_row - 1})')

excel_writer.save()
