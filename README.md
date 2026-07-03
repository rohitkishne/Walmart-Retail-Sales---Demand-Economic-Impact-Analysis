# Walmart Retail Sales - Demand & Economic Impact Analysis

This project performs a comprehensive data analysis of Walmart's retail sales to understand demand patterns and the economic factors that impact them. The analysis is built with Python, using Pandas, Matplotlib, and Seaborn to process the data and visualize insights.

## Project Structure

- `Graph/`: Directory containing generated visualizations (e.g., holiday impact, monthly seasonality, top stores, and correlation plots).
- `Raw Dataset/`: Directory containing the raw data file (`Walmart.csv`).
- `Walmart_Analysis.py`: Main Python script containing the entire data extraction, cleaning, and analysis process.
- `logger_setup.py`: Configuration script for setting up logging.
- `Walmart_Analysis.log`: Log file generated during the execution of the analysis script.
- `__pycache__/`: Compiled Python cache files.

## Business Questions Addressed

The analysis script systematically answers the following key business questions:

1. **Holiday Impact:** How much difference is there in average sales between holiday weeks and normal weeks?
2. **Top Performers:** Which are the top 10 stores in terms of total sales?
3. **Economic Correlations:** What is the relationship between economic factors (temperature, fuel price, unemployment, CPI) and sales?
4. **Seasonality:** What is the pattern of month-wise seasonality?
5. **Volatility:** Which stores show the most inconsistent (volatile) sales?

## Visualizations Generated

The script generates several visualizations saved in the `Graph/` directory to help illustrate the findings:
- `holiday_impact.png`: Comparison of average sales between holidays and non-holidays.
- `top_stores.png`: A bar chart displaying the top 10 performing stores.
- `walmart_correlation.png`: A heatmap illustrating the correlation between various economic factors and weekly sales.
- `monthly_seasonality.png`: A line chart depicting average sales trends across the months.

### Holiday Impact
![Holiday Impact](Graph/holiday_impact.png)

### Top Stores
![Top Stores](Graph/top_stores.png)

### Walmart Correlation
![Walmart Correlation](Graph/walmart_correlation.png)

### Monthly Seasonality
![Monthly Seasonality](Graph/monthly_seasonality.png)
