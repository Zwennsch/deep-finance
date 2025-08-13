import pandas_datareader as pdr
import matplotlib.pyplot as plt

start_data = '1950-01-01'
end_date = '2025-04-23'
# creating a dataframe and downloading the Consumer Price Index (CPI) data
cpi = pdr.DataReader('CPIAUCSL', 'fred', start_data, end_date)
# print(cpi.tail())
count_nan = cpi['CPIAUCSL'].isnull().sum()
# print(count_nan)

# transforming cpi into a year on year measure
cpi = cpi.pct_change(periods=12, axis = 0)*100
cpi = cpi.dropna()
# print(cpi.tail())

# select the last 240 rows i.e. the last 20 years
cpi_latest =cpi.iloc[-240:]

# mean and median
mean = cpi_latest['CPIAUCSL'].mean()
median = cpi_latest['CPIAUCSL'].median()

# Resetting the index, this way the former index (date) becomes a regular column that can be used
cpi = cpi.reset_index()
# Creating the chart
fig, ax = plt.subplots()
ax.scatter(cpi['DATE'], cpi['CPIAUCSL'], color = 'black',
s = 8, label = 'Change in CPI Year-on-Year')
plt.grid()
plt.legend()
plt.show()