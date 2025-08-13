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

# Calculating the skew
skew = cpi_latest["CPIAUCSL"].skew()
# Printing the result
print('The skew of the dataset: ' + str(skew))

# Plotting the histogram of the data
# fig, ax = plt.subplots()
# ax.hist(cpi['CPIAUCSL'], bins = 30, edgecolor = 'black', color = 'white')
# # Add vertical lines for better interpretation
# ax.axvline(mean, color='black', linestyle='--', label = 'Mean',
# linewidth = 2)
# ax.axvline(median, color='grey', linestyle='-.', label = 'Median',
# linewidth = 2)
# plt.grid()
# plt.legend()
# plt.show()

# Kurtosis

# Calculating the excess kurtosis
excess_kurtosis = cpi_latest["CPIAUCSL"].kurtosis()
# Printing the result
print('The excess kurtosis of the dataset: ' + str(excess_kurtosis))