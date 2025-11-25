
import pandas as pd



def get_database():

    month = 'October'  #Change Every month
    month_short = month[:3]

    df = pd.read_csv(f"Raw Files {month_short} 2025.csv")
#df['New Cat'] = df.apply(lambda x: "TOP UP" if x['Biller Tag'] in tutobp else x['Category'], axis = 1)
    df['Ref Cat'] = df['TransactionReference']+"-"+df['CategoryType']

    txn = pd.read_csv(f"TXN Files {month_short} 2025.csv")

    txn['Ref Cat'] = txn['TransactionReference']+"-"+txn['CategoryType']  
    txn1 = txn[txn['Status'] == 'SUCCESS']
    txn2 = txn1[['Ref Cat', 'RevenueAmount']]
    data = df.merge(txn2, how='left')
    data = data[['CategoryType', 'TerminalName', 'Merchant', 'TerminalID', 'TransactionReference', 'BillerName', 'Amount', 'TransactionDate', 'RevenueAmount']]
    data = data.drop_duplicates(subset=['TransactionReference', 'Amount', 'TransactionDate'])
    data['Merchant'] = data['Merchant'].str.strip()

    data = data[~data['Merchant'].str.contains('BTI')]


    data

    return data






