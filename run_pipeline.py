import os
import sys

# Add src/ to the python path so imports work correctly
sys.path.append(os.path.join(os.getcwd(), 'src'))

from src.generate_report import run_report_pipeline

if __name__ == "__main__":
    print("==================================================")
    print("STARTING UNEMPLOYMENT ANALYSIS PIPELINE EXECUTION")
    print("==================================================")
    
    # Run the report pipeline (which cleans data, runs visualizations, and outputs the report)
    run_report_pipeline()
    
    print("==================================================")
    print("PIPELINE EXECUTION COMPLETED SUCCESSFULLY!")
    print("Outputs generated:")
    print(" - dataset/Unemployment in India.csv")
    print(" - dataset/Unemployment_Rate_upto_11_2020.csv")
    print(" - outputs/unemployment_trend.png")
    print(" - outputs/statewise_unemployment.png")
    print(" - outputs/labour_participation.png")
    print(" - outputs/pie_chart.png")
    print(" - outputs/correlation_matrix.png")
    print(" - outputs/heatmap.png")
    print(" - report.docx")
    print("==================================================")
