import pandas as pd


tutobp = ['ETRIP', 'DISKARTECH','HELLOMONEY', 'RFID_ECARD', 'PAYEXPRESS', 'PAYMAYA_NEGOSYO', 'SHOPEE']

def get_database():



    df = pd.read_csv("Raw Files Jan 2025.csv")
    txn = pd.read_csv("TXN Files Jan 2025.csv")
    txn1 = txn[['Reference No', 'Rate', 'Revenue']]
    data = df.merge(txn1, how='left')
    data = data[['Category', 'Site name', 'Merchant', 'Terminal ID', 'Reference No', 'Biller Tag', 'Amount', 'Date In', 'Rate', 'Revenue']]
    data = data.drop_duplicates(subset=['Reference No', 'Amount'])
    data['Merchant'] = data['Merchant'].str.strip()
    data['in List'] = data['Biller Tag'].isin(tutobp)
    data['in List'] = str(data['in List'])


    data = data.rename(columns={"Rate":"Original Rate"})


    #mdata = data[data['Merchant'] == merchant]

    return data

data = get_database()

df = data[data['Biller Tag'] == 'HELLOMONEY']

print(df)