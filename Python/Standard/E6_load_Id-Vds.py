import pandas as pd
df=pd.read_csv(r'Sample/MOSFET_ID_VDS.csv')
print(df.columns)
print(df.shape)
print(df.describe())