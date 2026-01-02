import pandas as pd
import os

folder_path = r'H:\Varsity\BRAC (COURSES)\Third Year\CSE_424\new_datasets'
input_file = os.path.join(folder_path, 'Final_Master_Dataset.csv')
output_file = os.path.join(folder_path, 'CNN_Ready_Dataset.csv')

df = pd.read_csv(input_file)

# List of columns to KEEP
cols_to_keep = [
    'Date', 
    'BTC_Close', 
    'BTC_Volume', 
    'Hash_Rate', 
    'MVRV_Ratio', 
    'Unique_Addresses', 
    'SP500_Close', 
    'DXY_Close', 
    'M2SL'
]

# Create the lean dataset
df_lean = df[cols_to_keep]

# Save it
df_lean.to_csv(output_file, index=False)

print(f"Cleaned dataset saved to: {output_file}")
print(f"Remaining columns: {list(df_lean.columns)}")