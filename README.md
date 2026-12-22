# Data Cleaning & Visualization Project

## Key Features — all addressed
1. **Missing values, outliers, and duplicates:** missing categorical values are filled with the mode; missing numeric values with the median; exact duplicate rows are removed; impossible non-positive quantities/prices are removed; outliers in Sales and Profit are detected with the IQR rule and capped.
2. **Python libraries:** Pandas is used for data preparation and aggregation; Matplotlib and Seaborn are used for charts and the dashboard.
3. **Dashboard / visual report:** `sales_analysis_dashboard.png` combines sales by category, sales by region, monthly sales trend, and sales versus profit. The PDF report also includes the charts and written findings.

## Dataset
The retail transaction dataset is **synthetic and generated for this training project**, not data from a real company. Raw data: 864 rows. Cleaned data: 841 rows.

## Main files
- `raw_retail_sales_dataset.csv` — source data with deliberate quality issues.
- `cleaned_retail_sales_dataset.csv` — cleaned dataset.
- `data_cleaning_visualization.py` — complete reproducible Python workflow.
- `Data_Cleaning_Visualization_Project.ipynb` — notebook version.
- `sales_analysis_dashboard.png` — dashboard visual.
- `Project_Report.pdf` — final written report.
- `category_summary.csv`, `region_summary.csv`, `cleaning_summary.csv` — analysis outputs.

## Run
```bash
python -m pip install -r requirements.txt
python data_cleaning_visualization.py
```
