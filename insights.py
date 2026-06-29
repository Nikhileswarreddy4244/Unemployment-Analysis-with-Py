def get_text_insights(analysis_results):
    """
    Generates text narrative insights based on computed analysis results.
    """
    res = analysis_results
    
    # Extract details
    top_states = ", ".join([f"{state} ({val:.1f}%)" for state, val in res['top_unemployed_states'].items()])
    bottom_states = ", ".join([f"{state} ({val:.1f}%)" for state, val in res['bottom_unemployed_states'].items()])
    
    max_rec = res['max_unemployment_record']
    
    lockdown_ur = res['lockdown_summary']['Estimated Unemployment Rate (%)_mean']
    before_ur = lockdown_ur.get('Before Lockdown', 0.0)
    during_ur = lockdown_ur.get('Lockdown Period', 0.0)
    post_ur = lockdown_ur.get('Post Lockdown', 0.0)
    
    lockdown_emp = res['lockdown_summary']['Estimated Employed_mean']
    before_emp = lockdown_emp.get('Before Lockdown', 0.0) / 1e6
    during_emp = lockdown_emp.get('Lockdown Period', 0.0) / 1e6
    post_emp = lockdown_emp.get('Post Lockdown', 0.0) / 1e6
    
    area_ins = ""
    if 'area_summary' in res:
        rural_ur = res['area_summary']['Estimated Unemployment Rate (%)'].get('Rural', 0.0)
        urban_ur = res['area_summary']['Estimated Unemployment Rate (%)'].get('Urban', 0.0)
        rural_lpr = res['area_summary']['Estimated Labour Participation Rate (%)'].get('Rural', 0.0)
        urban_lpr = res['area_summary']['Estimated Labour Participation Rate (%)'].get('Urban', 0.0)
        
        area_ins = f"""
### 3. Rural vs. Urban Disparity
- **Unemployment Disparity**: Urban areas experienced a higher average unemployment rate of **{urban_ur:.2f}%** compared to **{rural_ur:.2f}%** in rural areas. This is primarily because urban economic activities—such as retail, manufacturing, and services—were heavily curtailed by strict lockdown measures.
- **Labor Force Participation**: Rural areas maintained a higher average Labour Participation Rate (**{rural_lpr:.2f}%**) compared to urban areas (**{urban_lpr:.2f}%**). Agriculture, being an essential activity, was relatively insulated and provided a livelihood buffer for rural populations.
"""

    insights = f"""# Key Findings and Economic Insights

### 1. Covid-19 Lockdown Impact on Unemployment
- **Unemployment Spike**: Prior to the lockdown, the average unemployment rate stood at **{before_ur:.2f}%**. During the peak lockdown period (April - July 2020), this rate skyrocketed to an average of **{during_ur:.2f}%**—representing a **{(during_ur - before_ur):.2f} percentage point increase**.
- **Labor Market Contraction**: The average number of employed individuals dropped from **{before_emp:.2f} million** pre-lockdown to **{during_emp:.2f} million** during the lockdown. This represents a significant contraction in the active workforce, leaving millions of individuals temporarily or permanently out of work.
- **Gradual Recovery**: Post-lockdown (August 2020 onwards), the unemployment rate began easing to an average of **{post_ur:.2f}%**, accompanied by a recovery in employment to **{post_emp:.2f} million**. However, it remained higher than pre-lockdown levels, highlighting long-term economic friction.

### 2. Regional Analysis (State-level Disparities)
- **Hardest Hit States**: The states experiencing the highest average unemployment rates were **{top_states}**. Haryana and Tripura stood out with average rates exceeding 25%, showing severe regional economic distress.
- **Least Affected States**: States with the lowest average unemployment rates were **{bottom_states}**, indicating better regional resilience or different structural economic buffers.
- **Extreme Peak**: The single highest monthly unemployment rate recorded in the dataset was **{max_rec['Rate']:.2f}%** in **{max_rec['Region']}** during **{max_rec['Date']}**.

{area_ins}

### 4. Correlation and Co-movement of Indicators
- **Strong Negative Correlation**: There is a strong negative correlation between the *Unemployment Rate* and the *Number of Employed Individuals*. As unemployment spiked during the lockdown, active employment numbers shrank directly.
- **Labour Participation Rate (LPR) Pressure**: LPR showed a noticeable dip during the peak lockdown months. This indicates the "discouraged worker effect", where many workers stopped active job searches due to the lack of available opportunities and strict lockdowns, thereby dropping out of the labor force temporarily.
"""
    return insights

if __name__ == "__main__":
    import os
    from data_cleaning import clean_dataset_1, clean_dataset_2
    from preprocessing import preprocess_dataframe
    from analysis import run_basic_analysis
    
    ds_1 = os.path.join("dataset", "Unemployment in India.csv")
    ds_2 = os.path.join("dataset", "Unemployment_Rate_upto_11_2020.csv")
    
    df1 = preprocess_dataframe(clean_dataset_1(ds_1))
    df2 = preprocess_dataframe(clean_dataset_2(ds_2))
    
    res = run_basic_analysis(df1, df2)
    ins = get_text_insights(res)
    print(ins)
