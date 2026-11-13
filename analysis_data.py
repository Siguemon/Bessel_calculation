import matplotlib.pyplot as plt
from scipy.special import jv
import numpy as np
import csv

file = r'./data.txt'

xx, yy = list(), list()

with open(file, 'r') as tmp:
    spam = csv.reader(tmp, delimiter='\t', quotechar='|')

    for row in spam:
        xx.append(float(row[0]))
        yy.append(float(row[1]))


fig = plt.figure(figsize=(10,5))
grid = plt.GridSpec(2,1)
ax = fig.add_subplot(grid[0])
bx = fig.add_subplot(grid[1], yscale='log')

#ax
ax.plot(xx, yy, label='Calculated')

yy2 = jv(1, xx)
ax.plot(xx, yy2, label='True')

ax.legend()

#bx
bx.plot(abs(yy - yy2))

plt.show()
