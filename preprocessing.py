import pandas as pd

def preprocess_dataframe(df):
    """
    Applies common preprocessing steps to the cleaned dataframe:
    - Extracts Month, Year, and Month Name
    - Classifies the Covid Lockdown periods
    """
    df = df.copy()
    
    # Extract temporal components
    df['Year'] = df['Date'].dt.year
    df['Month_Num'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.strftime('%B')
    
    # Classify Covid Lockdown Period
    # National lockdown in India was announced on 24 March 2020.
    # We define the lockdown phases:
    # 1. Before Lockdown: before April 2020
    # 2. Lockdown Period: April 2020 to July 2020 (inclusive)
    # 3. Post Lockdown: August 2020 onwards
    def classify_period(date):
        if date < pd.Timestamp('2020-04-01'):
            return 'Before Lockdown'
        elif date <= pd.Timestamp('2020-07-31'):
            return 'Lockdown Period'
        else:
            return 'Post Lockdown'
            
    df['Lockdown_Phase'] = df['Date'].apply(classify_period)
    
    # Ensure correct categories and order
    df['Lockdown_Phase'] = pd.Categorical(
        df['Lockdown_Phase'], 
        categories=['Before Lockdown', 'Lockdown Period', 'Post Lockdown'],
        ordered=True
    )
    
    # Standardize State/Region Names (if needed, stripping whitespaces is done, we can make title case)
    df['Region'] = df['Region'].str.title()
    
    return df

if __name__ == "__main__":
    import os
    from data_cleaning import clean_dataset_2
    
    ds_2 = os.path.join("dataset", "Unemployment_Rate_upto_11_2020.csv")
    df_clean = clean_dataset_2(ds_2)
    df_preprocessed = preprocess_dataframe(df_clean)
    
    print(df_preprocessed[['Date', 'Year', 'Month_Name', 'Lockdown_Phase']].head(10))
    print(df_preprocessed['Lockdown_Phase'].value_counts())
