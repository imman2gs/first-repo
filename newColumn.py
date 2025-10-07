import pandas as pd

insurance = pd.read_csv(r"E:\CODES 2025\ROAD TO DATA SCIENCE\CSV\archive\insurance.csv", index_col = 0)

for label, row in insurance.iterrows(): 
   insurance.loc[label, "region_length"] = len(row["region"])
   print(insurance)