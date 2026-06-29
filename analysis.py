import pandas as pd
import numpy as np

def run_basic_analysis(df1, df2):
    """
    Computes statistical summaries from both datasets.
    """
    results = {}
    
    # 1. Overall averages
    results['overall_df1'] = df1[['Estimated Unemployment Rate (%)', 'Estimated Employed', 'Estimated Labour Participation Rate (%)']].mean().to_dict()
    results['overall_df2'] = df2[['Estimated Unemployment Rate (%)', 'Estimated Employed', 'Estimated Labour Participation Rate (%)']].mean().to_dict()
    
    # 2. Lockdown impact analysis (using df2 as it contains state-level data with dates up to 11/2020)
    lockdown_summary = df2.groupby('Lockdown_Phase', observed=False).agg({
        'Estimated Unemployment Rate (%)': ['mean', 'max', 'min'],
        'Estimated Employed': ['mean', 'sum'],
        'Estimated Labour Participation Rate (%)': ['mean']
    }).round(2)
    
    # Flatten MultiIndex columns: ('Estimated Unemployment Rate (%)', 'mean') -> 'Estimated Unemployment Rate (%)_mean'
    lockdown_summary.columns = [f"{col[0]}_{col[1]}" for col in lockdown_summary.columns]
    results['lockdown_summary'] = lockdown_summary.to_dict()
    
    # 3. State-wise analysis
    state_avg = df2.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=False)
    results['top_unemployed_states'] = state_avg.head(5).to_dict()
    results['bottom_unemployed_states'] = state_avg.tail(5).to_dict()
    
    # Max unemployment rate observed in a single month
    max_unemp_idx = df2['Estimated Unemployment Rate (%)'].idxmax()
    max_record = df2.loc[max_unemp_idx]
    results['max_unemployment_record'] = {
        'Region': max_record['Region'],
        'Date': max_record['Date'].strftime('%B %Y'),
        'Rate': max_record['Estimated Unemployment Rate (%)']
    }
    
    # 4. Rural vs Urban Analysis (using df1)
    if 'Area' in df1.columns:
        area_summary = df1.groupby('Area').agg({
            'Estimated Unemployment Rate (%)': 'mean',
            'Estimated Labour Participation Rate (%)': 'mean',
            'Estimated Employed': 'mean'
        }).round(2)
        results['area_summary'] = area_summary.to_dict()
        
    return results

if __name__ == "__main__":
    import os
    from data_cleaning import clean_dataset_1, clean_dataset_2
    from preprocessing import preprocess_dataframe
    
    ds_1 = os.path.join("dataset", "Unemployment in India.csv")
    ds_2 = os.path.join("dataset", "Unemployment_Rate_upto_11_2020.csv")
    
    df1 = preprocess_dataframe(clean_dataset_1(ds_1))
    df2 = preprocess_dataframe(clean_dataset_2(ds_2))
    
    res = run_basic_analysis(df1, df2)
    
    print("\n--- COVID LOCKDOWN PHASES IMPACT (Dataset 2) ---")
    lp = res['lockdown_summary']
    for phase, values in lp['Estimated Unemployment Rate (%)_mean'].items():
        print(f"{phase}: Mean Unemployment Rate = {values}%")
        
    print("\n--- TOP 5 STATES BY AVERAGE UNEMPLOYMENT ---")
    for state, val in res['top_unemployed_states'].items():
        print(f"{state}: {val:.2f}%")
        
    print("\n--- RURAL VS URBAN UNEMPLOYMENT ---")
    if 'area_summary' in res:
        for area, val in res['area_summary']['Estimated Unemployment Rate (%)'].items():
            print(f"{area}: {val:.2f}%")
