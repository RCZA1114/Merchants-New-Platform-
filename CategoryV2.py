import pandas as pd

from Merchant import get_database
from openpyxl import workbook, load_workbook
from merchantlist import *

month = 'October'  #Change Every month

data = get_database()

rates =  pd.read_excel(f'Rates - {month} 2025.xlsx', sheet_name=f'{month} V2')
rates['Merchant'] = rates['Merchant'].str.strip()


def BP2(merchant):

    rate = rates[rates['Merchant']== merchant]
    mdata = data[data['Merchant']==merchant]
    mdata = mdata[mdata['CategoryType'] == 'Bills Payment']
    meralco = mdata[mdata['BillerName'] == 'Meralco']
    other = mdata[mdata['BillerName']!= 'Meralco']


    meralco['Rate'] = rate['Meralco'].sum()
    
    other['Rate'] = rate['Others (BP)'].sum()

    bp = pd.concat([meralco, other], ignore_index = True)

    bp['RevShare'] = bp['Rate']

    bp = bp[['CategoryType', 'TerminalName', 'Merchant', 'TerminalID', 'TransactionReference', 'BillerName', 'Amount', 'TransactionDate','Rate', 'RevShare']]

    return bp


def EL2(merchant):
    mdata = data[data['Merchant']==merchant]

    mdata = mdata[mdata['CategoryType'] == 'E-Load']

    def net(Merchant):
        rate = rates[rates['Merchant']== Merchant]
        return rate['ELOAD'].sum()

    mdata['Rate'] = mdata['Merchant'].apply(net)
    mdata['RevShare'] = mdata['Amount'] *  mdata['Rate']
    mdata = mdata[['CategoryType', 'TerminalName', 'Merchant', 'TerminalID', 'TransactionReference', 'BillerName', 'Amount', 'TransactionDate', 'Rate','RevShare']]
    return mdata

def TU2(merchant):
    
    mdata = data[data['Merchant']==merchant]
    mdata = mdata[mdata['CategoryType'] == 'Cash In']
    gcash = mdata[mdata['BillerName'] == 'GCash']
    maya = mdata[mdata['BillerName'] == 'Maya']
    smart = mdata[mdata['BillerName'] == 'Smart Retailer Wallet']
    other = mdata[mdata['BillerName'] != 'GCash']
    other = other[other['BillerName'] != 'Maya']
    other = other[other['BillerName'] != 'Smart Retailer Wallet']

    
    rate = rates[rates['Merchant']== merchant]

    gcash['Rate'] = rate['GCASH'].sum()
    #grab['Rate'] = rate['GRAB'].sum()
    maya['Rate'] = rate['PAYMAYA'].sum()
    other['Rate'] = rate['Others'].sum()
    smart['Rate'] = rate['SMART RETAILER'].sum()

    tu = pd.concat([gcash, maya, smart, other], ignore_index = True)

    tu['RevShare'] = tu['Amount'] *  tu['Rate']

    tu = tu[['CategoryType', 'TerminalName', 'Merchant', 'TerminalID', 'TransactionReference', 'BillerName', 'Amount', 'TransactionDate','Rate', 'RevShare']]

    tu = tu.drop_duplicates(subset=['TransactionReference', 'Amount'])

    return tu


def grab2(merchant):

    mdata = data[data['Merchant']==merchant]
    mdata = mdata[mdata['CategoryType'] == 'Grab']


    rate = rates[rates['Merchant']== merchant]

    mdata['Rate'] = rate['Grab'].sum()
    mdata['RevShare'] = mdata['Rate']
    mdata = mdata[['CategoryType', 'TerminalName', 'Merchant', 'TerminalID', 'TransactionReference', 'BillerName', 'Amount', 'TransactionDate', 'Rate', 'RevShare']]
    return mdata

#_______________________________________________________________________________________________________

