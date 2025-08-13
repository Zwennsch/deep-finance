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
cpi_latest =cpi.iloc[-480:]
cpi_mean = cpi_latest['CPIAUCSL'].mean()
print('The mean of CPI for the last 40 years is: ', str(cpi_mean), '%')

# Plotting the latest observations in black with a label
plt.plot(cpi_latest[:], color = 'black', linewidth = 1.5,
label = 'Change in CPI Year-on-Year')
# Plotting horizontal lines that represent the mean and the zero threshold
plt.axhline(y = cpi_mean, color = 'red', linestyle = 'dashed',
label = 'Mean')
plt.axhline(y = 0, color = 'blue', linestyle = 'dashed', linewidth = 1)
plt.grid()
plt.legend()
# plt.show()

median = cpi_latest['CPIAUCSL'].median()
print('median: ', median)

# Calculating the variance
variance = cpi_latest["CPIAUCSL"].var()
# Printing the result
print('The variance of the dataset: ' + str(variance), '%')

# Calculating the standard deviation
standard_deviation = cpi_latest["CPIAUCSL"].std()
# Printing the result
print('The standard deviation of the dataset: ' +
str(standard_deviation), '%')

# Calculating the range
range_metric = max(cpi["CPIAUCSL"]) - min(cpi["CPIAUCSL"])
# Printing the result
print('The range of the dataset: ' + str(range_metric), '%')
