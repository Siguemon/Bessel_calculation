import mpmath as mp
import csv
import matplotlib.pyplot as plt
import numpy as np
from numpy import pi

xx, cc, ss = list(), list(), list()

mp.mp.dps = 50

datafile_path = r'./datafiles'
file1 = r'cos_sin_data.txt'

with open(fr"{datafile_path}/{file1}") as f:
    next(f)
    reader = csv.reader(f, delimiter='\t', quotechar='|')

    for row in reader:
        x = mp.mpf(row[0])
        c = mp.mpf(row[1])
        s= mp.mpf(row[2])

        ref_c = mp.cos(x)
        ref_s = mp.sin(x)

        err_c = abs(c - ref_c)
        err_s = abs(s - ref_s)

        xx.append(x)
        cc.append(err_c)
        ss.append(err_s)
###
xx = np.array(xx)
cc = np.array(cc)
ss = np.array(ss)

###

fig = plt.figure(figsize=(10,5))
grid = plt.GridSpec(2,1)
ax = fig.add_subplot(grid[0], xscale='linear', yscale='linear')
bx = fig.add_subplot(grid[1], sharex=ax)

ax.plot(xx, cc)
bx.plot(xx, ss)

ax.set_xticks([2*k*pi for k in range(16)], [k for k in range(16)])

ax.grid(); bx.grid()
plt.show()
