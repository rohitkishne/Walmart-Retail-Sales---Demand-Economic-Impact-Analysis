# Import Libraries
import io
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
import logger_setup
import logging

# Create buffer
buffer = io.StringIO()

# Load & Read Data and EDA

df = pd.read_csv('./Raw Dataset/Walmart.csv')
logging.info("Data Loaded Successfully")
logging.info("Data Analysis Started...")

logging.info(f"Data Top 5 Rows Sample:\n {df.head()}")
logging.info(f"Data Bottom 5 Rows Sample:\n {df.tail()}")
logging.info(f"Data Shape: {df.shape}")

# df.info() information store into the buffer
df.info(buf=buffer)

# Get the data from the buffer into string 
info_string = buffer.getvalue()

logging.info(f"Data Information:\n {info_string}")

logging.info(f"Data Summary:\n {df.describe()}")

logging.info(f"Data contains NUll/NAN Values:\n {df.isnull().sum()}")

logging.info(f"Data contains Duplicates: {df.duplicated().sum()}")

logging.info(f"Data contains how many Stores: {df['Store'].nunique()}")

logging.info(f"Dataset Holiday_flag contains how many unique values along with frequency : {df['Holiday_Flag'].value_counts()}")

logging.info("Data Analysis Completed !")

logging.info("="*100)

# Data Cleaning
logging.info("Data Cleaning Started...")

df = df.dropna()
df['Date'] = pd.to_datetime(df['Date'], format=None, dayfirst=True)
df['Month'] = df['Date'].dt.month
df['Year'] = df['Date'].dt.year

buffer1 = io.StringIO()
df.info(buf=buffer1)
after_cleaning_df = buffer1.getvalue()
logging.info(f"Dataset after Cleaning:\n {after_cleaning_df}")

logging.info("Data Cleaning Completed !")
logging.info("="*100)

# Business Questions
"""
Q.1 - How much difference of average sale between holiday week and normal week?
Q.2 - Which are the top 10 stores as per total sales?
Q.3 - What is the relation of Economic factors (temperature, fuel price, unemployment, CPI) over Sales?
Q.4 - What is the pattern of Month-wise Seasonlity?
Q.5 - Which stores shows inconsistent (volatile) sales?

"""

# Analyse the dataset and Finding all the answers of these questions:
# Q.1 - Holiday vs non-holiday average sales:
holiday_impact = df.groupby('Holiday_Flag')['Weekly_Sales'].mean()
logging.info(f"Holiday Imapacts:\n {holiday_impact}")

# Create Graph
plt.figure(figsize=(10,5))
holiday_impact.plot(kind='bar', color=['steelblue','orange'])
plt.ticklabel_format(style='plain', axis='y')
plt.xticks([0,1],['Non-Holiday','Holiday'], rotation=0)
plt.title("Holiday vs Non-Holiday Average Sales")
plt.tight_layout()
plt.savefig("./Graph/holiday_impact.png")
plt.show()

# Q.2 - Top 10 performing stores: 
top_stores = df.groupby('Store')['Weekly_Sales'].sum().sort_values(ascending=False).head(10)
logging.info(f"Top 10 Stores:\n {top_stores}")

# Create Graph
plt.figure(figsize=(10,8))
top_stores.plot(kind='barh', color='seagreen')
plt.title("Top 10 Stores by Total Sales")
plt.gca().invert_yaxis()

def millions_billion(x, pos):
    if abs(x) >= 1e9:
        return f'{x/1e9:.0f}B'
    elif abs(x) >= 1e6:
        return f'{x/1e6:.0f}M'
    elif abs(x) >= 1e3:
        return f'{x/1e3:.0f}K'
    else:
        return str(int(x))

# Remove Scientific notation
plt.gca().xaxis.set_major_formatter(ticker.FuncFormatter(millions_billion))
plt.ylabel("Stores")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig("./Graph/top_stores.png")
plt.show()

# Q.3 -Correlation: Economic factors vs Sales:
corr = df[['Weekly_Sales', 'Temperature','Fuel_Price','Unemployment','CPI']].corr()
logging.info(f"Correlation between Economy vs Sales:\n {corr}")

# Create Graph
plt.figure(figsize=(7,5))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title("Correlation: Economic Factors vs Sales")
plt.tight_layout()
plt.savefig("./Graph/walmart_correlation.png")
plt.show()

# Q.4 - Monthly Seasonality Pattern: 
monthly_trend = df.groupby('Month')['Weekly_Sales'].mean()
logging.info(f"Monthly Seasonality Pattern:\n {monthly_trend}")

# Create Graph
plt.figure(figsize=(9,5))
monthly_trend.plot(kind='line', marker='o', color='crimson')
plt.title("Average Sales by Month (Seasonality)")
plt.xticks(range(1,13))
plt.tight_layout()
plt.savefig("./Graph/monthly_seasonality.png")
plt.show()

# Q.5 -  Most volatile stores (coefficient of variation): 
store_stats = df.groupby('Store')['Weekly_Sales'].agg(['mean', 'std'])
store_stats['cv'] = store_stats['std'] / store_stats['mean']
most_volatile = store_stats.sort_values('cv', ascending=False).head(5)
logging.info(f"Top 5 Volatile Stores:\n {most_volatile}")

