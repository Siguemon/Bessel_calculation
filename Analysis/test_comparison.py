import mpmath as mp
import csv
import matplotlib.pyplot as plt
import numpy as np

xx, kk, err = list(), list(), list()

mp.mp.dps = 50

datafile_path = r'./datafiles'
file1 = r'asym_bessel.txt'

with open(fr"{datafile_path}/{file1}") as f:
    next(f)
    reader = csv.reader(f, delimiter='\t', quotechar='|')

    for row in reader:
        x = mp.mpf(row[0])
        k = mp.mpf(row[1])
        cpp_result = mp.mpf(row[-1])

        reference = mp.besselj(0, x)

        error = abs(cpp_result - reference)

        # print(f"{x:.3e}\t{cpp_result:.5e}\t{reference:.5e}\t{error:.5e}")
        xx.append(x)
        kk.append(k)
        err.append(error)
###
xx = np.array(xx)
kk = np.array(kk)
err = np.array(err)

###

fig = plt.figure(figsize=(10,5))
grid = plt.GridSpec(2,1)
ax = fig.add_subplot(grid[0], xscale='log', yscale='log')
bx = fig.add_subplot(grid[1], sharex=ax)

ax.plot(xx, err)
ax.plot(xx, err, 'ro', ms=3)
ax.plot(xx, np.ones(len(xx))*1E-15, 'r--')

bx.plot(xx, kk)

plt.show()
