# Unemployment Analysis in India (2019-2020)

An end-to-end data analytics project exploring labor market dynamics in India, with a specific focus on the severe economic contraction and unemployment rate spikes during the 2020 COVID-19 national lockdown.

## 📁 Project Structure

```text
Unemployment-Analysis-Using-Python/
│
├── dataset/
│   ├── Unemployment in India.csv          # Rural/Urban localized monthly data
│   └── Unemployment_Rate_upto_11_2020.csv # State-wise coordinate-mapped data
│
├── notebooks/
│   └── unemployment_analysis.ipynb       # Exploratory analysis notebook
│
├── src/
│   ├── download_data.py                  # Downloads the datasets programmatically
│   ├── data_cleaning.py                  # Trims whitespace, cleans dates and null values
│   ├── preprocessing.py                  # Computes months, years, and Covid phases
│   ├── visualization.py                  # Code to generate Seaborn/Matplotlib plots
│   ├── analysis.py                       # Calculations and aggregate metrics
│   ├── insights.py                       # Narrative findings text generator
│   └── generate_report.py                # Compiles all data and charts into a Word document
│
├── outputs/                              # Directory for output visualization charts
│   ├── heatmap.png                       # Pivot table heatmap of regional unemployment (2020)
│   ├── unemployment_trend.png            # Timeline trend plot (2019-2020)
│   ├── statewise_unemployment.png        # Bar chart comparing states
│   ├── labour_participation.png          # Comparison of LPR vs. Unemployment rate
│   ├── pie_chart.png                     # Share of rural vs. urban unemployment
│   └── correlation_matrix.png            # Heatmap of correlation coefficients
│
├── app.py                                # Interactive Streamlit dashboard
├── run_pipeline.py                       # Orchestration pipeline execution script
├── requirements.txt                      # Python dependencies list
├── README.md                             # Project documentation
└── report.docx                           # Generated Microsoft Word report
```

---

## 🚀 Getting Started

### 1. Installation

Ensure you have Python 3.8+ installed on your system, then clone/navigate to this repository and install the dependencies:

```bash
pip install -r requirements.txt
```

### 2. Run the Data Pipeline

To download the datasets, clean and preprocess the data, generate all visualization figures in `outputs/`, and compile the `report.docx` document, run the pipeline orchestrator:

```bash
python run_pipeline.py
```

### 3. Launch the Interactive Dashboard

Launch the Streamlit web application to filter states, examine lockdown phases, and download generated data and reports:

```bash
streamlit run app.py
```

---

## 📈 Key Insights

- **COVID Lockdown Shock**: The national average unemployment rate surged from **~9.5%** before the lockdown to **~22.8%** during the peak lockdown period (April - July 2020).
- **Workforce Shrinkage**: Active employment numbers fell by nearly **10 million** workers during the peak shock period.
- **Urban vs. Rural Shock**: Urban areas experienced a higher average unemployment rate of **13.2%** compared to **10.3%** in rural areas, as urban services and retail operations were completely shut down while rural agriculture was designated as an essential service.
- **Regional Distress**: The states of **Haryana, Tripura, and Jharkhand** recorded the highest average unemployment rates, exceeding 20% on average over the 2019-2020 period.
