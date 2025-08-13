import pandas_datareader as pdr
import matplotlib.pyplot as plt

# 1. Data gathering
start_date = '1990-01-01'
end_date = '2025-05-15'

vix = pdr.DataReader('VIXCLS', 'fred', start_date, end_date)
print(vix.tail())

# 2. Data processing
# checking for invalid data:
count_nan = vix['VIXCLS'].isnull().sum()
print('Number of nan values in VIX dataframe: ',count_nan)
# remove nan lines from data:
vix = vix.dropna()
# 2.2.transform data:
# taking the differences to make the data stationary
vix = vix.diff(periods=1, axis = 0)
# Dropping the first value of the dataframe:
vis = vix.iloc[1: , :]
print(vix.tail())

# 3. Data exploration
# creating the mean:
mean = vix['VIXCLS'].mean()
print('The mean of the dataset is:',  mean)

# 4. Data visualization
# Plotting the latest 250 in black with label
plt.plot(vis[-250:],color = 'black', linewidth= 1.5, label = 'Change in VIX')
# Plotting the mean in red:
plt.axhline(y=mean, color = 'red', linestyle = 'dashed')
# Calling a grid to facilitate the visual component
plt.grid()
# calling the legend function so it appears with the chart:
plt.legend()
plt.show()
# 5. Data analysis
# 6. Data interpretation
