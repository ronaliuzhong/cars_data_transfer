list = open("brand_data_period.txt", "w")
import pandas as pd

current_data = pd.read_excel('merged_with_all_ratings_and_patents_v8.xlsx')
current_data = current_data[["brand", "year"]]
brand_row = {}

for index, row in current_data.iterrows():
    brand = row['brand']
    year = row['year']
    if brand not in brand_row:
        brand_row[brand] = [year, year]
    else:
        if year < brand_row[brand][0]:
            brand_row[brand][0] = year
        if year > brand_row[brand][1]:
            brand_row[brand][1] = year

for brand in brand_row:
    starting_year = brand_row[brand][0]
    ending_year = brand_row[brand][1]
    list.write(f'{brand}: {starting_year}-{ending_year}\n')
    
# to create an excel version of the list with two columns
# installed openpyxl
from openpyxl import Workbook

wb = Workbook()
ws = wb.active

for brand in brand_row:
    starting_year = brand_row[brand][0]
    ending_year = brand_row[brand][1]
    appendable = f"{starting_year}-{ending_year}"
    ws.append([brand, appendable])

wb.save("brand_data_period.xlsx")
list.close()