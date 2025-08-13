import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

data = np.linspace(-3, 3, 1000)
mean = 0
std = 1
# generate the function of the normal distribution
pdf = stats.norm.pdf(data, mean, std)

# plot the pdf
plt.plot(data, pdf, '-', color = 'black', lw = 2)
plt.axvline(mean, color = 'black', linestyle = '--')
plt.grid()
plt.show()