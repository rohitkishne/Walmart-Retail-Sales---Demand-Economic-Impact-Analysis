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

---

## 📊 Business Insights

### 1. 🛒 Holiday Weeks Drive Higher Sales
Holiday weeks generate **~7.8% higher average weekly sales** compared to non-holiday weeks:
- **Non-Holiday Average:** ~$1,041,256
- **Holiday Average:** ~$1,122,888

Despite holidays representing only **~7% of total weeks** (450 out of 6,435 records), their sales spike is consistent and measurable — confirming that promotional campaigns and seasonal demand significantly lift revenue during these periods.

---

### 2. 🏆 Top 10 Stores by Total Sales
The highest-grossing stores across the entire dataset are:

| Rank | Store | Total Sales |
|------|-------|-------------|
| 1 | Store 20 | ~$301.4M |
| 2 | Store 4  | ~$299.5M |
| 3 | Store 14 | ~$289.0M |
| 4 | Store 13 | ~$286.5M |
| 5 | Store 2  | ~$275.4M |
| 6 | Store 10 | ~$271.6M |
| 7 | Store 27 | ~$253.9M |
| 8 | Store 6  | ~$223.8M |
| 9 | Store 1  | ~$222.4M |
| 10 | Store 39 | ~$207.4M |

**Store 20** leads overall, with Stores 4 and 14 closely following — indicating a small cluster of high-volume outlets driving a disproportionate share of total revenue.

---

### 3. 📉 Economic Factors Have Weak Influence on Sales
The correlation analysis reveals that macro-economic variables have **minimal linear impact** on weekly sales:

| Economic Factor | Correlation with Weekly Sales |
|----------------|-------------------------------|
| Unemployment   | **-0.11** (weak negative)     |
| CPI            | **-0.07** (weak negative)     |
| Temperature    | **-0.06** (weak negative)     |
| Fuel Price     | **+0.01** (near zero)         |

- **Unemployment** shows the strongest (yet still weak) negative correlation — stores in regions with higher unemployment tend to have slightly lower sales.
- **Fuel Price** is essentially uncorrelated with sales, suggesting customers continue shopping regardless of fuel cost changes.
- **None** of the economic factors are strong standalone predictors of weekly sales, pointing to the dominance of store-level and seasonal factors instead.

---

### 4. 📅 December & November Are Peak Sales Months
Monthly average weekly sales reveal a clear seasonal pattern:

| Month | Avg Weekly Sales |
|-------|-----------------|
| January  | ~$923,885 *(lowest)* |
| June     | ~$1,064,325 |
| November | ~$1,147,266 |
| **December** | **~$1,281,864** *(highest)* |

- **December** is the strongest month, driven by holiday shopping and festive demand.
- **November** is the second peak — reflecting early holiday & Thanksgiving purchasing.
- **January** is the weakest month, showing a post-holiday sales slump.
- Mid-year months (June–August) show moderate consistent demand.

---

### 5. ⚠️ Most Volatile Stores (Inconsistent Sales)
Using the Coefficient of Variation (CV = std/mean), the top 5 most volatile stores are:

| Store | Mean Weekly Sales | Std Dev | CV (Volatility) |
|-------|------------------|---------|-----------------|
| Store 35 | ~$919,725 | ~$211,243 | **0.230** *(most volatile)* |
| Store 7  | ~$570,617 | ~$112,585 | 0.197 |
| Store 15 | ~$623,313 | ~$120,539 | 0.193 |
| Store 29 | ~$539,451 | ~$99,120  | 0.184 |
| Store 23 | ~$1,389,864 | ~$249,788 | 0.180 |

- **Store 35** has the highest sales volatility — its performance fluctuates the most week-to-week, posing a forecasting challenge.
- **Store 23** is interesting — it is both a high-revenue store and highly volatile, suggesting irregular demand spikes.
- High-CV stores require more dynamic inventory management and targeted demand planning.

---

## ✅ Conclusion

This analysis of Walmart's retail sales data across **45 stores** and **6,435 weekly records** surfaces several actionable findings:

- **Holiday promotions work:** Holiday weeks consistently outperform normal weeks by nearly 8%, validating the business case for aggressive seasonal campaigns.
- **A few stores dominate revenue:** The top 10 stores (led by Store 20 at ~$301M) contribute a disproportionately large share of total sales. These stores deserve premium inventory and staffing allocation.
- **Economic indicators are poor short-term predictors:** CPI, fuel price, and temperature have near-zero correlations with weekly sales. Demand at Walmart appears largely inelastic to these macro factors — store-specific and seasonal drivers matter far more.
- **Q4 is Walmart's power quarter:** December peaks at ~$1.28M average weekly sales — 39% above January's trough of ~$923K. Supply chain readiness for November–December is critical.
- **Volatile stores need special attention:** Stores like 35, 7, and 15 show high week-to-week inconsistency. Investing in better local demand forecasting for these locations can reduce stockouts and overstock situations.

Overall, the data supports a **seasonality-first, store-centric** strategy for Walmart's retail planning — with holiday readiness and top-store performance optimization being the highest-leverage levers for sales growth.
