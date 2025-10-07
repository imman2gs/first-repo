import pandas as pd
import numpy as np

insurance = pd.read_csv(r"E:\CODES 2025\ROAD TO DATA SCIENCE\CSV\archive\insurance.csv", index_col = 0)


toPay = insurance["charges"]
customers= np.logical_and(toPay > 5000, toPay < 10000)
customers2 = insurance[customers]

print(customers2)

