from openpyxl import workbook, load_workbook
import os
import pandas as pd



def change_month(folder):
    dir_list = os.listdir(folder)
    for f in dir_list:
        wb = load_workbook(f"{folder}/{f}")
        #df = pd.read_excel(f"{folder}/{f}", sheet_name = "Transactions")
        ws = wb['Summary']
        ws['A3'].value = "For June 2025"
        file_name = f.replace(" June 2025.xlsx", "")
        ws['A1'].value = file_name

        #print(ws['A3'].value)
        wb.save(f"{folder}/{f}")

change_month("Merchant List")