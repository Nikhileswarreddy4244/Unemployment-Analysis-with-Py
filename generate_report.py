import os
import datetime
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Import custom analysis & visualization modules
from data_cleaning import clean_dataset_1, clean_dataset_2
from preprocessing import preprocess_dataframe
from analysis import run_basic_analysis
from insights import get_text_insights
from visualization import (
    plot_unemployment_trend,
    plot_statewise_unemployment,
    plot_labour_participation,
    plot_pie_chart,
    plot_correlation_matrix,
    plot_monthly_heatmap
)

def setup_document_styles(doc):
    """
    Sets up custom typography and colors for the Word Document to make it look premium.
    """
    # Color palette
    NAVY = RGBColor(31, 78, 121)     # Heading Color
    CHARCOAL = RGBColor(51, 51, 51)  # Body text
    SLATE = RGBColor(112, 128, 144)  # Subtitles / Secondary text
    
    # Configure Normal style
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Arial'
    style_normal.font.size = Pt(11)
    style_normal.font.color.rgb = CHARCOAL
    
    # Configure Heading 1
    style_h1 = doc.styles['Heading 1']
    style_h1.font.name = 'Arial'
    style_h1.font.size = Pt(18)
    style_h1.font.bold = True
    style_h1.font.color.rgb = NAVY
    
    # Configure Heading 2
    style_h2 = doc.styles['Heading 2']
    style_h2.font.name = 'Arial'
    style_h2.font.size = Pt(14)
    style_h2.font.bold = True
    style_h2.font.color.rgb = SLATE

def add_cover_page(doc):
    """
    Adds a clean, professional cover page.
    """
    # Spacing before title
    for _ in range(3):
        doc.add_paragraph()
        
    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("UNEMPLOYMENT ANALYSIS IN INDIA\n(2019-2020)")
    run_title.font.size = Pt(26)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(31, 78, 121)
    
    # Subtitle
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("An analysis of regional trends, Rural-Urban differences, and the economic shock of the COVID-19 lockdown")
    run_sub.font.size = Pt(13)
    run_sub.font.italic = True
    run_sub.font.color.rgb = RGBColor(112, 128, 144)
    
    # Spacing before metadata
    for _ in range(8):
        doc.add_paragraph()
        
    # Metadata block
    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    run_meta = p_meta.add_run("Prepared by: Data Science & Economic Research Team\n")
    run_meta.font.bold = True
    run_meta.font.size = Pt(11)
    
    run_date = p_meta.add_run(f"Date: {datetime.date.today().strftime('%B %d, %Y')}\nProject: Unemployment Analysis using Python")
    run_date.font.size = Pt(10)
    run_date.font.color.rgb = RGBColor(128, 128, 128)
    
    # Add page break
    doc.add_page_break()

def generate_docx_report(df1, df2, res, output_path):
    """
    Creates and saves the Word report with embedded plots and insights.
    """
    doc = Document()
    setup_document_styles(doc)
    
    # Cover Page
    add_cover_page(doc)
    
    # Executive Summary
    doc.add_heading("Executive Summary", level=1)
    p_exec = doc.add_paragraph(
        "This report provides an in-depth, quantitative analysis of unemployment rates and labor dynamics in India "
        "between 2019 and 2020. The primary focus of this study is to examine the structural shifts in the labor market, "
        "understand the differences between rural and urban employment, and measure the severe economic shock "
        "induced by the COVID-19 national lockdown initiated in March 2020. "
        "By utilizing two complementary datasets covering regional and localized economic indicators, we outline the "
        "sharp contraction in active employment, the subsequent rise in unemployment rates, regional state-wise variations, "
        "and trends in labor force participation."
    )
    p_exec.style = doc.styles['Normal']
    
    doc.add_heading("1. Temporal Trend & Lockdown Impact", level=1)
    doc.add_paragraph(
        "A temporal analysis of the unemployment rate shows a sharp, historic spike coinciding directly with the "
        "implementation of the national lockdown. Below is the graphical representation showing the national average "
        "unemployment trend, highlighting the peak lockdown period (April - July 2020)."
    )
    
    # Insert Trend Plot
    trend_plot = os.path.join("outputs", "unemployment_trend.png")
    if os.path.exists(trend_plot):
        doc.add_picture(trend_plot, width=Inches(6.0))
        p_cap = doc.add_paragraph("Figure 1: National Average Unemployment Rate Trend (2019-2020)")
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.runs[0].font.size = Pt(9.5)
        p_cap.runs[0].font.italic = True
        
    doc.add_paragraph(
        f"Prior to the lockdown, the average unemployment rate was steady at approximately {res['lockdown_summary']['Estimated Unemployment Rate (%)_mean']['Before Lockdown']:.2f}%. "
        f"During the peak lockdown period (April to July 2020), this metric surged to {res['lockdown_summary']['Estimated Unemployment Rate (%)_mean']['Lockdown Period']:.2f}%, "
        f"while the active employed population contracted substantially. Post-lockdown months showed a gradual recovery, "
        f"bringing the average back down to {res['lockdown_summary']['Estimated Unemployment Rate (%)_mean']['Post Lockdown']:.2f}%, although labor market friction persisted."
    )
    
    doc.add_heading("2. Regional State-Wise Disparities", level=1)
    doc.add_paragraph(
        "Unemployment was not distributed evenly across the Indian subcontinent. Highly industrial states and those dependent "
        "on migratory labor showed varied levels of resilience. The figure below highlights the average unemployment rates "
        "recorded across different states during the full period."
    )
    
    # Insert Statewise Plot
    state_plot = os.path.join("outputs", "statewise_unemployment.png")
    if os.path.exists(state_plot):
        doc.add_picture(state_plot, width=Inches(6.0))
        p_cap = doc.add_paragraph("Figure 2: Average Unemployment Rate by Indian State (2019-2020)")
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.runs[0].font.size = Pt(9.5)
        p_cap.runs[0].font.italic = True
        
    top_states_str = ", ".join([f"{k} ({v:.1f}%)" for k, v in res['top_unemployed_states'].items()])
    doc.add_paragraph(
        f"Our analysis reveals that the states hardest hit by unemployment were {top_states_str}. "
        f"Conversely, states with the lowest average unemployment rate included "
        f"{', '.join([f'{k} ({v:.1f}%)' for k, v in res['bottom_unemployed_states'].items()])}. "
        f"An extreme peak in unemployment rate of {res['max_unemployment_record']['Rate']:.2f}% was observed in "
        f"{res['max_unemployment_record']['Region']} during {res['max_unemployment_record']['Date']}."
    )
    
    # Add page break
    doc.add_page_break()
    
    doc.add_heading("3. Rural vs. Urban Dynamics", level=1)
    doc.add_paragraph(
        "The economic structure of rural India, which is heavily reliant on agriculture, behaved differently from "
        "the urban economy during the pandemic. Below is the share of average unemployment rate distribution by area."
    )
    
    # Insert Area Pie Chart
    pie_plot = os.path.join("outputs", "pie_chart.png")
    if os.path.exists(pie_plot):
        doc.add_picture(pie_plot, width=Inches(4.5))
        p_cap = doc.add_paragraph("Figure 3: Rural vs. Urban Unemployment Distribution")
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.runs[0].font.size = Pt(9.5)
        p_cap.runs[0].font.italic = True
        
    if 'area_summary' in res:
        rural_ur = res['area_summary']['Estimated Unemployment Rate (%)']['Rural']
        urban_ur = res['area_summary']['Estimated Unemployment Rate (%)']['Urban']
        doc.add_paragraph(
            f"Urban areas saw a significantly higher average unemployment rate of {urban_ur:.2f}% compared to "
            f"{rural_ur:.2f}% in rural areas. The agricultural sector, being designated as an essential service, "
            f"was allowed to operate with fewer restrictions, thereby absorbing rural labor. In contrast, urban industries "
            f"like construction, trade, hospitality, and retail experienced complete halts, driving up city-level job loss."
        )
        
    doc.add_heading("4. Labour Participation and Macroeconomic Indicators", level=1)
    doc.add_paragraph(
        "A critical indicator of labor market health is the Labour Participation Rate (LPR). LPR measures the percentage "
        "of the working-age population that is either employed or actively seeking work. During the lockdown, many workers "
        "stopped looking for employment altogether (discouraged worker effect), causing a drop in LPR."
    )
    
    # Insert LPR Plot
    lpr_plot = os.path.join("outputs", "labour_participation.png")
    if os.path.exists(lpr_plot):
        doc.add_picture(lpr_plot, width=Inches(6.0))
        p_cap = doc.add_paragraph("Figure 4: Labour Participation Rate vs. Unemployment Rate over Time")
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.runs[0].font.size = Pt(9.5)
        p_cap.runs[0].font.italic = True
        
    # Insert Correlation Plot
    corr_plot = os.path.join("outputs", "correlation_matrix.png")
    if os.path.exists(corr_plot):
        doc.add_picture(corr_plot, width=Inches(5.0))
        p_cap = doc.add_paragraph("Figure 5: Correlation Matrix of Key Economic Indicators")
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.runs[0].font.size = Pt(9.5)
        p_cap.runs[0].font.italic = True

    doc.add_heading("5. Policy Recommendations and Conclusion", level=1)
    doc.add_paragraph(
        "The analysis highlights key areas of vulnerability in India's employment ecosystem. Based on these findings, "
        "we suggest the following policy directives:\n\n"
        "1. Urban Employment Guarantees: While rural areas benefit from schemes like MGNREGA, there is an urgent need "
        "for structured urban employment guarantee programs to support informal urban labor during economic shocks.\n"
        "2. Skilling and Re-skilling: Creating targeted vocational programs in states with high baseline unemployment "
        "(such as Haryana and Tripura) to transition workers into resilient sectors.\n"
        "3. Strengthening Social Safety Nets: Developing digital registries for informal and gig-economy workers to enable "
        "direct benefit transfers (DBT) rapidly in times of crisis.\n"
        "4. Agricultural Modernization: Facilitating supply chains for rural economies to ensure agricultural labor "
        "productivity remains high."
    )
    
    # Save document
    doc.save(output_path)
    print(f"Professional Word report successfully compiled and saved to {output_path}")

def run_report_pipeline():
    # Setup directories
    os.makedirs("outputs", exist_ok=True)
    
    ds_1 = os.path.join("dataset", "Unemployment in India.csv")
    ds_2 = os.path.join("dataset", "Unemployment_Rate_upto_11_2020.csv")
    
    # Load and clean
    df1_clean = clean_dataset_1(ds_1)
    df2_clean = clean_dataset_2(ds_2)
    
    # Preprocess
    df1 = preprocess_dataframe(df1_clean)
    df2 = preprocess_dataframe(df2_clean)
    
    # Visualizations
    out_dir = "outputs"
    plot_unemployment_trend(df1, df2, os.path.join(out_dir, "unemployment_trend.png"))
    plot_statewise_unemployment(df2, os.path.join(out_dir, "statewise_unemployment.png"))
    plot_labour_participation(df2, os.path.join(out_dir, "labour_participation.png"))
    plot_pie_chart(df1, os.path.join(out_dir, "pie_chart.png"))
    plot_correlation_matrix(df2, os.path.join(out_dir, "correlation_matrix.png"))
    plot_monthly_heatmap(df2, os.path.join(out_dir, "heatmap.png"))
    
    # Analysis
    res = run_basic_analysis(df1, df2)
    
    # Generate Word Document
    generate_docx_report(df1, df2, res, "report.docx")

if __name__ == "__main__":
    run_report_pipeline()
