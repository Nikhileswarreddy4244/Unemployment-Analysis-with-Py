import os
import streamlit as pd_st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Setup page config
pd_st.set_page_config(
    page_title="India Unemployment Analysis (2019-2020)",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
pd_st.markdown("""
<style>
    /* Global styles */
    .main {
        background-color: #f8f9fa;
    }
    h1, h2, h3 {
        color: #1f4e79 !important;
        font-family: 'Helvetica Neue', Arial, sans-serif;
    }
    
    /* Card design */
    .metric-card {
        background-color: #ffffff;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
        border-left: 5px solid #1f4e79;
        margin-bottom: 20px;
    }
    .metric-card.alert {
        border-left: 5px solid #e74c3c;
    }
    .metric-title {
        font-size: 14px;
        color: #7f8c8d;
        text-transform: uppercase;
        font-weight: bold;
        margin-bottom: 5px;
    }
    .metric-value {
        font-size: 28px;
        font-weight: bold;
        color: #2c3e50;
    }
    .metric-desc {
        font-size: 12px;
        color: #95a5a6;
        margin-top: 5px;
    }
    
    /* Button styles */
    div.stButton > button {
        background-color: #1f4e79 !important;
        color: white !important;
        border-radius: 5px !important;
        border: none !important;
        padding: 10px 20px !important;
        font-weight: bold !important;
        transition: all 0.3s ease !important;
    }
    div.stButton > button:hover {
        background-color: #2c3e50 !important;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1) !important;
        transform: translateY(-2px);
    }
</style>
""", unsafe_allow_html=True)

# Helper function to load data
@pd_st.cache_data
def load_and_preprocess_data():
    from src.data_cleaning import clean_dataset_1, clean_dataset_2
    from src.preprocessing import preprocess_dataframe
    
    ds_1 = os.path.join("dataset", "Unemployment in India.csv")
    ds_2 = os.path.join("dataset", "Unemployment_Rate_upto_11_2020.csv")
    
    df1 = preprocess_dataframe(clean_dataset_1(ds_1))
    df2 = preprocess_dataframe(clean_dataset_2(ds_2))
    return df1, df2

try:
    df1, df2 = load_and_preprocess_data()
    data_loaded = True
except Exception as e:
    data_loaded = False
    pd_st.error(f"Error loading datasets. Please make sure the data pipeline has been run first.\nError: {e}")

if data_loaded:
    # Sidebar
    pd_st.sidebar.image("https://img.icons8.com/color/96/chart-line---v1.png", width=80)
    pd_st.sidebar.title("Navigation")
    app_mode = pd_st.sidebar.radio(
        "Go to",
        ["Overview & KPIs", "Lockdown Impact", "Regional Variations", "Rural vs. Urban Analysis", "Correlations & Datasets", "Download Reports"]
    )
    
    # Sidebar Filters (apply to views dynamically)
    pd_st.sidebar.markdown("---")
    pd_st.sidebar.markdown("### Global Filters")
    
    # State selection
    states = sorted(df2['Region'].unique())
    selected_states = pd_st.sidebar.multiselect("Select States", states, default=states)
    
    # Date selection
    min_date = df2['Date'].min().to_pydatetime()
    max_date = df2['Date'].max().to_pydatetime()
    selected_date_range = pd_st.sidebar.slider(
        "Date Range",
        min_value=min_date,
        max_value=max_date,
        value=(min_date, max_date),
        format="MMM YYYY"
    )
    
    # Filter datasets based on selection
    df1_filtered = df1[
        (df1['Region'].isin(selected_states)) & 
        (df1['Date'] >= pd.Timestamp(selected_date_range[0])) & 
        (df1['Date'] <= pd.Timestamp(selected_date_range[1]))
    ]
    df2_filtered = df2[
        (df2['Region'].isin(selected_states)) & 
        (df2['Date'] >= pd.Timestamp(selected_date_range[0])) & 
        (df2['Date'] <= pd.Timestamp(selected_date_range[1]))
    ]

    # Overall Metrics helper
    avg_unemp = df2_filtered['Estimated Unemployment Rate (%)'].mean()
    max_row = df2_filtered.loc[df2_filtered['Estimated Unemployment Rate (%)'].idxmax()] if not df2_filtered.empty else None
    avg_employed = df2_filtered['Estimated Employed'].mean() / 1e6

    # ================= PAGE 1: OVERVIEW =================
    if app_mode == "Overview & KPIs":
        pd_st.title("📊 Unemployment Analysis Dashboard (2019-2020)")
        pd_st.markdown(
            "An interactive dashboard exploring labor market shocks and regional employment variations in India "
            "before, during, and after the 2020 Covid-19 national lockdown."
        )
        
        # KPI Row
        col1, col2, col3, col4 = pd_st.columns(4)
        
        with col1:
            pd_st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Average Unemployment Rate</div>
                <div class="metric-value">{avg_unemp:.2f}%</div>
                <div class="metric-desc">Across selected states & date range</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col2:
            if max_row is not None:
                pd_st.markdown(f"""
                <div class="metric-card alert">
                    <div class="metric-title">Peak Unemployment Rate</div>
                    <div class="metric-value">{max_row['Estimated Unemployment Rate (%)']:.1f}%</div>
                    <div class="metric-desc">In {max_row['Region']} ({max_row['Date'].strftime('%B %Y')})</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                pd_st.markdown("""
                <div class="metric-card alert">
                    <div class="metric-title">Peak Unemployment Rate</div>
                    <div class="metric-value">N/A</div>
                    <div class="metric-desc">No data selected</div>
                </div>
                """, unsafe_allow_html=True)
                
        with col3:
            pd_st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Average Employed Workforce</div>
                <div class="metric-value">{avg_employed:.2f}M</div>
                <div class="metric-desc">Active workers in selected criteria</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col4:
            avg_lpr = df2_filtered['Estimated Labour Participation Rate (%)'].mean()
            pd_st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Labour Participation Rate</div>
                <div class="metric-value">{avg_lpr:.2f}%</div>
                <div class="metric-desc">Average percentage of active workforce</div>
            </div>
            """, unsafe_allow_html=True)

        pd_st.markdown("### National Unemployment Rate Trend")
        if not df2_filtered.empty:
            # Interactive Line Chart of Trend using Plotly
            trend_df = df2_filtered.groupby('Date')['Estimated Unemployment Rate (%)'].mean().reset_index()
            fig = px.line(
                trend_df,
                x='Date',
                y='Estimated Unemployment Rate (%)',
                title='National Monthly Average Unemployment Rate (%)',
                markers=True,
                labels={'Estimated Unemployment Rate (%)': 'Unemployment Rate (%)'},
                color_discrete_sequence=['#e74c3c']
            )
            # Add Lockdown highlight shading
            fig.add_vrect(
                x0="2020-04-01", x1="2020-07-31", 
                fillcolor="yellow", opacity=0.15, 
                layer="below", line_width=0,
                annotation_text="Peak Covid Lockdown Phase", 
                annotation_position="top left"
            )
            fig.update_layout(
                hovermode='x unified',
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)'
            )
            pd_st.plotly_chart(fig, use_container_width=True)
        else:
            pd_st.warning("No data matches the selected filters. Please expand your filter options in the sidebar.")

    # ================= PAGE 2: LOCKDOWN IMPACT =================
    elif app_mode == "Lockdown Impact":
        pd_st.title("☣️ COVID-19 Lockdown Shock Analysis")
        pd_st.markdown(
            "Detailing the severe contraction in employment and spikes in unemployment rate when the national "
            "lockdown was enforced in March 2020."
        )
        
        # Calculate before vs during vs after averages
        lockdown_grp = df2_filtered.groupby('Lockdown_Phase', observed=False).agg({
            'Estimated Unemployment Rate (%)': 'mean',
            'Estimated Employed': 'mean',
            'Estimated Labour Participation Rate (%)': 'mean'
        }).reset_index()
        
        col1, col2 = pd_st.columns(2)
        
        with col1:
            pd_st.markdown("#### Average Unemployment Rate by Lockdown Phase")
            fig_bar = px.bar(
                lockdown_grp,
                x='Lockdown_Phase',
                y='Estimated Unemployment Rate (%)',
                color='Lockdown_Phase',
                color_discrete_map={
                    'Before Lockdown': '#27ae60',
                    'Lockdown Period': '#e74c3c',
                    'Post Lockdown': '#f39c12'
                },
                text_auto='.2f',
                labels={'Lockdown_Phase': 'Phase', 'Estimated Unemployment Rate (%)': 'Avg Unemployment Rate (%)'}
            )
            fig_bar.update_layout(showlegend=False)
            pd_st.plotly_chart(fig_bar, use_container_width=True)
            
        with col2:
            pd_st.markdown("#### Average Employed Population (in Millions)")
            lockdown_grp['Employed (Millions)'] = lockdown_grp['Estimated Employed'] / 1e6
            fig_emp = px.bar(
                lockdown_grp,
                x='Lockdown_Phase',
                y='Employed (Millions)',
                color='Lockdown_Phase',
                color_discrete_map={
                    'Before Lockdown': '#2ecc71',
                    'Lockdown Period': '#c0392b',
                    'Post Lockdown': '#e67e22'
                },
                text_auto='.1f',
                labels={'Lockdown_Phase': 'Phase', 'Employed (Millions)': 'Employed Population (Millions)'}
            )
            fig_emp.update_layout(showlegend=False)
            pd_st.plotly_chart(fig_emp, use_container_width=True)
            
        pd_st.markdown("### Detailed Lockdown Metrics Table")
        pd_st.dataframe(
            df2_filtered.groupby('Lockdown_Phase', observed=False).agg({
                'Estimated Unemployment Rate (%)': ['mean', 'min', 'max'],
                'Estimated Employed': 'mean',
                'Estimated Labour Participation Rate (%)': 'mean'
            }).round(2),
            use_container_width=True
        )

    # ================= PAGE 3: REGIONAL VARIATIONS =================
    elif app_mode == "Regional Variations":
        pd_st.title("🗺️ Statewise Unemployment Rates")
        pd_st.markdown("Comparing average unemployment rates across different states and territories.")
        
        state_avg = df2_filtered.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=False).reset_index()
        
        col1, col2 = pd_st.columns([2, 1])
        
        with col1:
            fig_state = px.bar(
                state_avg,
                x='Estimated Unemployment Rate (%)',
                y='Region',
                orientation='h',
                title='Average Unemployment Rate by State (Ordered)',
                color='Estimated Unemployment Rate (%)',
                color_continuous_scale='Reds',
                labels={'Region': 'State', 'Estimated Unemployment Rate (%)': 'Average Unemployment Rate (%)'},
                height=800
            )
            fig_state.update_layout(yaxis={'categoryorder': 'total ascending'})
            pd_st.plotly_chart(fig_state, use_container_width=True)
            
        with col2:
            pd_st.markdown("#### Top 5 States by Unemployment")
            pd_st.dataframe(state_avg.head(5), hide_index=True, use_container_width=True)
            
            pd_st.markdown("#### Bottom 5 States by Unemployment")
            pd_st.dataframe(state_avg.tail(5).iloc[::-1], hide_index=True, use_container_width=True)
            
            pd_st.markdown("### Monthly Regional Heatmap (2020)")
            pd_st.write("Below is the monthly average unemployment heatmap showing the localized spike in April-May 2020.")
            if os.path.exists(os.path.join("outputs", "heatmap.png")):
                pd_st.image(os.path.join("outputs", "heatmap.png"), use_container_width=True)

    # ================= PAGE 4: RURAL VS URBAN =================
    elif app_mode == "Rural vs. Urban Analysis":
        pd_st.title("🚜 Rural vs. 🏢 Urban Labor Analysis")
        pd_st.markdown("Understanding how different economic sectors and areas responded during the crisis.")
        
        if 'Area' in df1_filtered.columns:
            area_avg = df1_filtered.groupby('Area')['Estimated Unemployment Rate (%)'].mean().reset_index()
            
            col1, col2 = pd_st.columns(2)
            
            with col1:
                pd_st.markdown("#### Average Unemployment Share")
                fig_pie = px.pie(
                    area_avg,
                    names='Area',
                    values='Estimated Unemployment Rate (%)',
                    color='Area',
                    color_discrete_map={'Rural': '#3498db', 'Urban': '#f1c40f'},
                    hole=0.4
                )
                pd_st.plotly_chart(fig_pie, use_container_width=True)
                
            with col2:
                pd_st.markdown("#### Labor Participation Rate by Area")
                area_lpr = df1_filtered.groupby('Area')['Estimated Labour Participation Rate (%)'].mean().reset_index()
                fig_lpr = px.bar(
                    area_lpr,
                    x='Area',
                    y='Estimated Labour Participation Rate (%)',
                    color='Area',
                    color_discrete_map={'Rural': '#2980b9', 'Urban': '#f39c12'},
                    text_auto='.2f'
                )
                pd_st.plotly_chart(fig_lpr, use_container_width=True)
                
            # Area line plot over time
            pd_st.markdown("#### Area-wise Unemployment Rate Trend over Time")
            area_trend = df1_filtered.groupby(['Date', 'Area'])['Estimated Unemployment Rate (%)'].mean().reset_index()
            fig_area_trend = px.line(
                area_trend,
                x='Date',
                y='Estimated Unemployment Rate (%)',
                color='Area',
                color_discrete_map={'Rural': '#3498db', 'Urban': '#f1c40f'},
                markers=True
            )
            pd_st.plotly_chart(fig_area_trend, use_container_width=True)
        else:
            pd_st.warning("The loaded dataset does not contain Rural/Urban classification.")

    # ================= PAGE 5: CORRELATIONS & DATASETS =================
    elif app_mode == "Correlations & Datasets":
        pd_st.title("🧮 Numeric Correlations & Data Previews")
        
        col1, col2 = pd_st.columns([1, 1])
        
        with col1:
            pd_st.markdown("#### Feature Correlation Heatmap")
            # Calculate correlation matrix
            numeric_cols = ['Estimated Unemployment Rate (%)', 'Estimated Employed', 'Estimated Labour Participation Rate (%)', 'longitude', 'latitude']
            cols_to_use = [col for col in numeric_cols if col in df2_filtered.columns]
            corr = df2_filtered[cols_to_use].corr()
            
            fig_corr = px.imshow(
                corr,
                text_auto='.3f',
                color_continuous_scale='RdBu_r',
                aspect="auto",
                title="Correlation Heatmap"
            )
            pd_st.plotly_chart(fig_corr, use_container_width=True)
            
        with col2:
            pd_st.markdown("#### Summary Insights")
            pd_st.markdown("""
            - **Unemployment & Employment**: Strong negative correlation exists. As unemployment increased, employed numbers plummeted drastically.
            - **Labour Participation (LPR) & Unemployment**: During the lockdown, LPR and Unemployment showed a complex interaction—as unemployment surged, the overall LPR actually dipped, showing that discouraged workers ceased looking for jobs altogether.
            - **Geographic Correlations**: Longitude and latitude metrics do not present structural correlation with macroeconomic trends directly, but show localized clustering.
            """)
            
        # Data previews
        pd_st.markdown("### Raw Data Preview")
        tab1, tab2 = pd_st.tabs(["Dataset 1: Area & Regions", "Dataset 2: States & Coordinates"])
        
        with tab1:
            pd_st.dataframe(df1_filtered, use_container_width=True)
            
        with tab2:
            pd_st.dataframe(df2_filtered, use_container_width=True)

    # ================= PAGE 6: DOWNLOADS =================
    elif app_mode == "Download Reports":
        pd_st.title("📥 Export Analysis Results")
        pd_st.markdown(
            "You can export the results of this analysis, download the generated professional Microsoft Word report, "
            "or download the cleaned data files as CSVs."
        )
        
        col1, col2 = pd_st.columns(2)
        
        with col1:
            pd_st.markdown("### 📄 Microsoft Word Report")
            pd_st.write(
                "A professionally formatted document including the Executive Summary, temporal and regional analyses, "
                "rural vs. urban dynamics, embedded charts, and policy recommendations."
            )
            
            report_path = "report.docx"
            if os.path.exists(report_path):
                with open(report_path, "rb") as file:
                    pd_st.download_button(
                        label="Download Word Report (.docx)",
                        data=file,
                        file_name="India_Unemployment_Analysis_Report.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    )
                pd_st.success("✅ Report generated and ready for download.")
            else:
                pd_st.warning("⚠️ Report file not found. Please run the data pipeline to generate it.")
                if pd_st.button("Generate Report Now"):
                    with pd_st.spinner("Executing pipeline..."):
                        try:
                            from src.generate_report import run_report_pipeline
                            run_report_pipeline()
                            pd_st.rerun()
                        except Exception as ex:
                            pd_st.error(f"Error executing pipeline: {ex}")
                            
        with col2:
            pd_st.markdown("### 📊 Cleaned Datasets")
            pd_st.write("Download the preprocessed datasets for further analysis in other tools.")
            
            csv1 = df1_filtered.to_csv(index=False).encode('utf-8')
            pd_st.download_button(
                label="Download Cleaned Dataset 1 (CSV)",
                data=csv1,
                file_name="cleaned_unemployment_india.csv",
                mime="text/csv"
            )
            
            csv2 = df2_filtered.to_csv(index=False).encode('utf-8')
            pd_st.download_button(
                label="Download Cleaned Dataset 2 (CSV)",
                data=csv2,
                file_name="cleaned_unemployment_coordinates.csv",
                mime="text/csv"
            )
else:
    pd_st.warning("Please wait for the datasets to download and data cleaning pipeline to execute.")
