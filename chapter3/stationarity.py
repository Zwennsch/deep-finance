import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller
# Importing the KPSS library
from statsmodels.tsa.stattools import kpss

print(np.sin(np.pi/2))

# Creating the first time series using sine waves
length = np.pi * 2 * 5
# np.sin  computes the sine of each value in the given array
sinewave = np.sin(np.arange(0, length, length / 1000))
# Creating the second time series using trending sine waves
sinewave_ascending = np.sin(np.arange(0, length, length / 1000))
# print(sinewave_ascending)

# Defining the trend variable
a = 0.01
# Looping to add a trend factor
for i in range(len(sinewave_ascending)):
    sinewave_ascending[i] = a + sinewave_ascending[i]
    a = 0.01 + a

# ADF testing | Normal sine wave
print('p-value of sinwave: %f' % adfuller(sinewave)[1])
# ADF testing | Ascending sine wave
print('p-value of sinwave ascending: %f' % adfuller(sinewave_ascending)[1])

# KPSS testing | Normal sine wave
print('KPSS_p-value sinwave: %f' % kpss(sinewave)[1])
# KPSS testing | Ascending sine wave
print('KPSS p-value sinwave_ascending: %f' % kpss(sinewave_ascending)[1])
# KPSS testing while taking into account the trend | Ascending sine wave
print('KPSS p-value ascending with regression: %f' % kpss(sinewave_ascending, regression = 'ct')[1])
'''
The 'ct' argument is used to check if the dataset is stationary
around a trend. By default, the argument is 'c' which is used
to check if the data is stationary around a constant.
'''

# Plotting the series
plt.plot(sinewave, label = 'Sine Wave', color = 'black')
plt.plot(sinewave_ascending, label = 'Ascending Sine Wave',
color = 'grey')
plt.grid()
plt.legend()
plt.show()
