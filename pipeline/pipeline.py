import pandas as pd 

import sys 

print ('arguments', sys.argv)
month = int(sys.argv[1])

df = pd.DataFrame({'day':[1,2,3],'num_customers':[89,43,65]})

df['month'] = month

print (df.head())

df.to_parquet(f'output_{month}.parquet')

print(f'pipeline data, month = {month}')

