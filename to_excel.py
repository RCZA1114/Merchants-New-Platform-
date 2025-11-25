import pandas as pd
from Category import EL, TU, grab
from CategoryV2 import EL2, TU2, grab2
from openpyxl import workbook, load_workbook
from Refresh import refreshing
from merchantlist import *

month = 'Oct 2025'

def v1(list):
    for merchant in list:
        #bp = BP(merchant)
        el = EL(merchant) 
        tu = TU(merchant)
        gb = grab(merchant)

        data = pd.concat([el, tu, gb], ignore_index = True)
        data = data.drop_duplicates()

        data = data.rename(columns={'CategoryType': 'Category', 'TerminalName': 'Site name', 'TerminalID': 'Terminal ID' , 'TransactionReference': 'Reference No' , 'BillerName': 'Biller Tag' ,'TransactionDate': 'Date In' ,'RevShare': 'Revenue'})
        wb = load_workbook(f"Merchant Base File.xlsx") #Make sure the path is correct.
        ws = wb['Summary']
        ws['A3'].value = "For Oct 2025"
            #file_name = f.replace(" June 2025.xlsx", "")
        ws['A1'].value = merchant
        wb.save(f"Merchant List/{merchant} {month}.xlsx")

        #wt = wb['Transactions']
        with pd.ExcelWriter(f"Merchant List/{merchant} {month}.xlsx", engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
            #Write the new DataFrame to a new sheet
            data.to_excel(writer, sheet_name='Transactions', index=False)
            wb.save(f"Merchant List/{merchant} {month}.xlsx")

def v2(list):
    for merchant in list:
        #bp = BP2(merchant)
        el = EL2(merchant) 
        tu = TU2(merchant)
        gb = grab2(merchant)

        data = pd.concat([el, tu, gb], ignore_index = True)
        data = data.drop_duplicates()

        wb = load_workbook(f"Merchant Base File.xlsx") #Make sure the path is correct.
        
        ws = wb['Summary']
        ws['A3'].value = "For July 2025"
            #file_name = f.replace(" June 2025.xlsx", "")
        ws['A1'].value = merchant
        wb.save(f"Merchant List/{merchant} {month}.xlsx")

        #wt = wb['Transactions']
        with pd.ExcelWriter(f"Merchant List/{merchant} {month}.xlsx", engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
            #Write the new DataFrame to a new sheet
            data.to_excel(writer, sheet_name='Transactions', index=False)
            
            wb.save(f"Merchant List/{merchant} {month}.xlsx")



merch_list = ['ALWAYS OPEN', 'BATANGAS STATE UNIVERSITY', 'CLEARMART', 'BUYMORE','BW SUPERBAKERSHOP',
              'CALAMBA DOCTORS', 'CMFN PHARMACY', 'DAILY MED', 'DAY-TO-DAY', 'DR. CARE',
              'HEALTHY BREW', 'HINO MOTORS', 'ILT FOOD PRODUCTS', 'JULIET BUSINESS CENTER',
              'K2 PHARMACY', 'LANDERS', 'LICA LAND', 'LIMKETKAI', 'MEDICARE', 'METRO', 'OBW', 'ORTIGAS MALL',
              'PRINCE', 'RAEMULLAN LAND', 'SABULARSE PHARMACY', 'SELAH', 'SHELL', 'SIMON PLAZA',
              'THE OUTLETS AT PUEBLO VERDE', 'THREE IN ONE MART', 'TOP BANK', 'TWIN BEE', 'VMMC'
              ]

#v1(merch_list)
v2(['LANDERS'])
refreshing()