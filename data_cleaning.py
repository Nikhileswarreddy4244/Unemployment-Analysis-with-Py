import pandas as pd
import numpy as np

def clean_dataset_1(file_path):
    """
    Cleans the 'Unemployment in India.csv' dataset.
    This dataset has columns: Region, Date, Frequency, Estimated Unemployment Rate (%), Estimated Employed, Estimated Labour Participation Rate (%), Area
    """
    print(f"Cleaning dataset 1: {file_path}")
    # Load dataset
    df = pd.read_csv(file_path)
    
    # Strip whitespace from column names
    df.columns = df.columns.str.strip()
    
    # Drop rows that are completely null (there are usually empty rows at the end)
    df.dropna(how='all', inplace=True)
    # Drop rows where critical fields like Region or Date are null
    df.dropna(subset=['Region', 'Date'], inplace=True)
    
    # Clean string values and strip whitespaces
    for col in ['Region', 'Frequency', 'Area']:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
            
    # Clean the date column (it has leading/trailing whitespaces and is formatted as dd-mm-yyyy)
    df['Date'] = df['Date'].str.strip()
    df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y', errors='coerce')
    
    # Drop rows where Date could not be parsed
    df.dropna(subset=['Date'], inplace=True)
    
    # Sort by Date and Region
    df.sort_values(by=['Date', 'Region'], inplace=True)
    
    print(f"Dataset 1 cleaned. Rows: {len(df)}")
    return df

def clean_dataset_2(file_path):
    """
    Cleans the 'Unemployment_Rate_upto_11_2020.csv' dataset.
    This dataset has columns: Region, Date, Frequency, Estimated Unemployment Rate (%), Estimated Employed, Estimated Labour Participation Rate (%), Region.1, longitude, latitude
    """
    print(f"Cleaning dataset 2: {file_path}")
    df = pd.read_csv(file_path)
    
    # Strip whitespace from column names
    df.columns = df.columns.str.strip()
    
    # Drop completely null rows
    df.dropna(how='all', inplace=True)
    df.dropna(subset=['Region', 'Date'], inplace=True)
    
    # Clean string values
    for col in ['Region', 'Frequency']:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
            
    # Clean and parse Date
    df['Date'] = df['Date'].str.strip()
    df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y', errors='coerce')
    df.dropna(subset=['Date'], inplace=True)
    
    # Sort
    df.sort_values(by=['Date', 'Region'], inplace=True)
    
    print(f"Dataset 2 cleaned. Rows: {len(df)}")
    return df

if __name__ == "__main__":
    import os
    ds_1 = os.path.join("dataset", "Unemployment in India.csv")
    ds_2 = os.path.join("dataset", "Unemployment_Rate_upto_11_2020.csv")
    
    df1 = clean_dataset_1(ds_1)
    df2 = clean_dataset_2(ds_2)
    
    print("Dataset 1 columns:", df1.columns.tolist())
    print("Dataset 2 columns:", df2.columns.tolist())
