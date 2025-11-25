
import os
import pandas as pd



def change_month(folder):
    revenue = []
    split = []
    dir_list = os.listdir(folder)
    for f in dir_list:
        df = pd.read_excel(f"{folder}/{f}", sheet_name = "Transactions")
        rev = df['Revenue'].sum()
        file_name = f.replace(" July 2025.xlsx", "")
        split.append(file_name)
        revenue.append(rev)

    fl = {'File': split, 'Revenue':revenue}
    fd = pd.DataFrame(fl)

    return fd

y = "MIMOs"
data = change_month(y)
data.to_excel(f"{y} Revenue List.xlsx", index = False, header = True)