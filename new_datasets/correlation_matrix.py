import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# 1. SET YOUR LOCAL FOLDER PATH
folder_path = r'H:\Varsity\BRAC (COURSES)\Third Year\CSE_424\new_datasets'
file_name = 'Final_Master_Dataset.csv'
full_path = os.path.join(folder_path, file_name)

# 2. LOAD DATA
if not os.path.exists(full_path):
    print(f"Error: {file_name} not found in {folder_path}. Please run the merge script first.")
else:
    df = pd.read_csv(full_path)

    # 3. SELECT FEATURES FOR CORRELATION
    # We drop the redundant High/Low/Open columns to focus on the core signals
    cols_to_analyze = [
        'BTC_Close', 'BTC_Volume', 'Hash_Rate', 'MVRV_Ratio', 
        'Unique_Addresses', 'SP500_Close', 'DXY_Close', 'M2SL'
    ]
    
    # Filter only columns that exist in your dataset
    available_cols = [c for c in cols_to_analyze if c in df.columns]
    corr_matrix = df[available_cols].corr()

    # 4. PLOT HEATMAP WITH YLGN COLORMAP
    plt.figure(figsize=(12, 10))
    
    # YlGn = Yellow to Green colormap
    sns.heatmap(corr_matrix, 
                annot=True, 
                cmap='YlGn', 
                fmt=".2f", 
                linewidths=0.5,
                square=True,
                cbar_kws={"shrink": .8})

    plt.title('Bitcoin Market Drivers: Correlation Matrix', fontsize=16, pad=20)
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    
    # Save the plot to your local folder
    plot_output = os.path.join(folder_path, 'Correlation_Heatmap_YlGn.png')
    plt.savefig(plot_output, dpi=300, bbox_inches='tight')
    
    plt.show()

    # 5. PRINT SUMMARY
    print("-" * 30)
    print("CORRELATION ANALYSIS COMPLETE")
    print("-" * 30)
    print(f"Heatmap saved to: {plot_output}")
    print("\nStrongest correlations with Bitcoin Price:")
    print(corr_matrix['BTC_Close'].sort_values(ascending=False))