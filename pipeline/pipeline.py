import sys
   import pandas as pd

# Get month from command line argument
month = sys.argv[1]

# Create dataframe with month, day, and passengers
data = {
    'month': [month, month],
    'day': [1, 2],
    'passengers': [150, 200]
}

df = pd.DataFrame(data)

print(f'Pipeline for month {month}')
print(df)

# Save to parquet
output_file = f'data_{month}.parquet'
df.to_parquet(output_file)
print(f'\nData saved to: {output_file}')