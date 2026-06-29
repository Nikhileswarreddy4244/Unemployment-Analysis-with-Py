import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set premium styling
sns.set_theme(style="whitegrid")
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['figure.dpi'] = 150

# Curated Color Palettes
PRIMARY_COLOR = "#1f77b4"  # Modern blue
SECONDARY_COLOR = "#ff7f0e"  # Accent orange
PALETTE = sns.color_palette("viridis", as_cmap=False)
COOL_PALETTE = ["#2b5c8f", "#4682b4", "#5f9ea0", "#8fbc8f", "#d8bfd8"]

def plot_unemployment_trend(df1, df2, output_path):
    """
    Generates unemployment_trend.png.
    Shows the national average unemployment rate trend over time.
    """
    plt.figure(figsize=(12, 6))
    
    # Calculate national monthly mean for both datasets
    trend1 = df1.groupby('Date')['Estimated Unemployment Rate (%)'].mean().reset_index()
    trend2 = df2.groupby('Date')['Estimated Unemployment Rate (%)'].mean().reset_index()
    
    plt.plot(trend1['Date'], trend1['Estimated Unemployment Rate (%)'], marker='o', linewidth=2.5, color='#e74c3c', label='Dataset 1 (Region & Area)')
    plt.plot(trend2['Date'], trend2['Estimated Unemployment Rate (%)'], marker='s', linewidth=2.5, color='#2c3e50', label='Dataset 2 (Region & Coordinates)')
    
    # Highlight Lockdown phase (April 2020 - July 2020)
    plt.axvspan(pd.Timestamp('2020-04-01'), pd.Timestamp('2020-07-31'), color='yellow', alpha=0.2, label='Peak Lockdown Period')
    
    plt.title('National Average Unemployment Rate Trend in India (2019-2020)', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Estimated Unemployment Rate (%)', fontsize=12)
    plt.legend(frameon=True, facecolor='white', edgecolor='none')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Saved trend plot to {output_path}")

def plot_statewise_unemployment(df, output_path):
    """
    Generates statewise_unemployment.png.
    Shows a bar plot of average unemployment rate across Indian states.
    """
    plt.figure(figsize=(12, 8))
    
    # Calculate average unemployment rate per region
    state_avg = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=False).reset_index()
    
    # Create gradient colors for bars
    colors = sns.color_palette("coolwarm", len(state_avg))
    
    sns.barplot(
        data=state_avg,
        y='Region',
        x='Estimated Unemployment Rate (%)',
        palette=colors,
        hue='Region',
        legend=False
    )
    
    plt.title('Average Unemployment Rate by Indian State (2019-2020)', fontsize=14, fontweight='bold', pad=15)
    plt.ylabel('State', fontsize=12)
    plt.xlabel('Estimated Unemployment Rate (%)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5, axis='x')
    plt.tight_layout()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Saved statewise plot to {output_path}")

def plot_labour_participation(df, output_path):
    """
    Generates labour_participation.png.
    Compares the Labour Participation Rate over time.
    """
    plt.figure(figsize=(12, 6))
    
    # Group by date and calculate average labour participation rate
    lpr_trend = df.groupby('Date')['Estimated Labour Participation Rate (%)'].mean().reset_index()
    ur_trend = df.groupby('Date')['Estimated Unemployment Rate (%)'].mean().reset_index()
    
    fig, ax1 = plt.subplots(figsize=(12, 6))
    
    # Primary axis - LPR
    color = '#2980b9'
    ax1.set_xlabel('Date', fontsize=12)
    ax1.set_ylabel('Labour Participation Rate (%)', color=color, fontsize=12)
    ax1.plot(lpr_trend['Date'], lpr_trend['Estimated Labour Participation Rate (%)'], color=color, marker='o', linewidth=2.5, label='Labour Participation Rate')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # Secondary axis - UR
    ax2 = ax1.twinx()
    color = '#e74c3c'
    ax2.set_ylabel('Unemployment Rate (%)', color=color, fontsize=12)
    ax2.plot(ur_trend['Date'], ur_trend['Estimated Unemployment Rate (%)'], color=color, marker='x', linestyle='--', linewidth=2, label='Unemployment Rate')
    ax2.tick_params(axis='y', labelcolor=color)
    
    plt.title('Comparison of Labour Participation Rate vs. Unemployment Rate in India', fontsize=14, fontweight='bold', pad=15)
    fig.tight_layout()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Saved labour participation plot to {output_path}")

def plot_pie_chart(df, output_path):
    """
    Generates pie_chart.png.
    Shows the distribution/share of average unemployment rate in Rural vs Urban areas.
    """
    if 'Area' not in df.columns:
        print("Skipping pie chart because 'Area' column is missing from the provided dataset.")
        return
        
    plt.figure(figsize=(8, 8))
    
    area_avg = df.groupby('Area')['Estimated Unemployment Rate (%)'].mean().reset_index()
    
    colors = ['#3498db', '#f1c40f']
    explode = (0.05, 0)  # slightly pop out the rural slice
    
    plt.pie(
        area_avg['Estimated Unemployment Rate (%)'],
        labels=area_avg['Area'],
        autopct='%1.1f%%',
        startangle=140,
        colors=colors,
        explode=explode,
        shadow=True,
        textprops={'fontsize': 12, 'weight': 'bold'}
    )
    
    plt.title('Average Unemployment Rate Distribution by Area (Rural vs Urban)', fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Saved pie chart to {output_path}")

def plot_correlation_matrix(df, output_path):
    """
    Generates correlation_matrix.png.
    Heatmap of correlations between numeric variables.
    """
    plt.figure(figsize=(8, 6))
    
    # Identify numeric columns for correlation
    numeric_cols = [
        'Estimated Unemployment Rate (%)', 
        'Estimated Employed', 
        'Estimated Labour Participation Rate (%)',
        'longitude',
        'latitude'
    ]
    cols_to_use = [col for col in numeric_cols if col in df.columns]
    
    corr = df[cols_to_use].corr()
    
    sns.heatmap(
        corr,
        annot=True,
        cmap='coolwarm',
        fmt=".3f",
        linewidths=0.5,
        vmin=-1,
        vmax=1,
        cbar=True,
        square=True,
        annot_kws={"size": 11, "weight": "bold"}
    )
    
    plt.title('Correlation Matrix of Unemployment and Economic Indicators', fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Saved correlation matrix to {output_path}")

def plot_monthly_heatmap(df, output_path):
    """
    Generates heatmap.png.
    Visualizes regional unemployment rates across months in a table heatmap.
    """
    plt.figure(figsize=(14, 10))
    
    # Create pivot table: Region as index, Month as columns, mean Unemployment Rate as values
    # Filter for 2020 to show the Covid effect clearly month-by-month
    df_2020 = df[df['Date'].dt.year == 2020].copy()
    
    # Sort months chronologically
    df_2020['Month_Name'] = pd.Categorical(
        df_2020['Month_Name'],
        categories=['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
        ordered=True
    )
    
    pivot_df = df_2020.pivot_table(
        index='Region',
        columns='Month_Name',
        values='Estimated Unemployment Rate (%)',
        aggfunc='mean'
    ).fillna(0)
    
    sns.heatmap(
        pivot_df,
        cmap='YlOrRd',
        annot=True,
        fmt=".1f",
        linewidths=.5,
        cbar_kws={'label': 'Average Unemployment Rate (%)'}
    )
    
    plt.title('State-wise Monthly Average Unemployment Rate Heatmap (2020)', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('State', fontsize=12)
    plt.tight_layout()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Saved monthly heatmap plot to {output_path}")

if __name__ == "__main__":
    import os
    from data_cleaning import clean_dataset_1, clean_dataset_2
    from preprocessing import preprocess_dataframe
    
    ds_1 = os.path.join("dataset", "Unemployment in India.csv")
    ds_2 = os.path.join("dataset", "Unemployment_Rate_upto_11_2020.csv")
    
    df1 = preprocess_dataframe(clean_dataset_1(ds_1))
    df2 = preprocess_dataframe(clean_dataset_2(ds_2))
    
    out_dir = "outputs"
    plot_unemployment_trend(df1, df2, os.path.join(out_dir, "unemployment_trend.png"))
    plot_statewise_unemployment(df2, os.path.join(out_dir, "statewise_unemployment.png"))
    plot_labour_participation(df2, os.path.join(out_dir, "labour_participation.png"))
    plot_pie_chart(df1, os.path.join(out_dir, "pie_chart.png"))
    plot_correlation_matrix(df2, os.path.join(out_dir, "correlation_matrix.png"))
    plot_monthly_heatmap(df2, os.path.join(out_dir, "heatmap.png"))
