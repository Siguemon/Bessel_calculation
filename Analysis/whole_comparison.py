import mpmath as mp
import csv
import matplotlib.pyplot as plt
import numpy as np
import sys

class WrongUsage(Exception): pass

try : pathtofile = sys.argv[1]
except : raise WrongUsage(fr"Usage : $ ./{sys.argv[0]} <path/to/file.txt>")

xx, kk, err = list(), list(), list()

mp.mp.dps = 50

with open(pathtofile) as f:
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
ax = fig.add_subplot(grid[0], xscale='log', yscale='log', ylabel="Différence absolue")
bx = fig.add_subplot(grid[1], sharex=ax, yscale='log', xlabel='$x$', ylabel="Nombre de termes calculés")

ax.plot(xx, err, 'k-')
# ax.plot(xx, err, 'ro', ms=1)
ax.plot(xx, np.ones(len(xx))*1E-15, 'r--')

bx.plot(xx, kk, 'k-')

y_lo, y_hi = ax.get_ylim()
ax.fill_between([0,16], [y_hi,y_hi], color='C0', alpha=1/3)
ax.fill_between([16,1E3], [y_hi,y_hi], color='C3', alpha=1/3)
ax.set_xlim(0, 20)
ax.set_ylim(y_lo, y_hi)

bx.grid(axis='y', which='both')


plt.show()
