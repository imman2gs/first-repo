import pandas as pd
import numpy as np

insurance = pd.read_csv(r"E:\CODES 2025\ROAD TO DATA SCIENCE\CSV\archive\insurance.csv", index_col = 0)

region2 = insurance[(insurance["region"] == "southwest") | (insurance["region"] == "southeast")]
print(region2)
