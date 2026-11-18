import matplotlib.pyplot as plt
import numpy as np
import csv
from scipy.special import jv
import sys

###functions
def convoluate(data, mean_range=3): #à revoir elle marche bof
    val = 2*mean_range + 1 #left and right + the center value so 2k+1

    tot = data[val:].copy()
    for i in range(val):
        tot += data[i : i-val]

    return tot/(val)

### rest of the prgm

n = int(sys.argv[1])
mean_range = int(sys.argv[2]) #for convolution of data2

datafile_path = r'./datafiles'

### import & format data from the first file (small values)
file1 = r'small_bessel.txt'

xx1, yy1, kk1 = list(), list(), list()

with open(fr'{datafile_path}/{file1}') as csvfile:
    next(csvfile)
    tmp = csv.reader(csvfile, delimiter='\t', quotechar='|')
    for row in tmp :
        xx1.append(float(row[0]))
        kk1.append(float(row[1]))
        yy1.append(float(row[2]))

xx1, yy1, kk1 = np.array(xx1), np.array(yy1), np.array(kk1)

### import & format data from the second file (asymptotic development)
file2 = r'asym_bessel.txt'

xx2, yy2, kk2 = list(), list(), list()

with open(fr'{datafile_path}/{file2}') as csvfile:
    next(csvfile)
    tmp = csv.reader(csvfile, delimiter='\t', quotechar='|')
    for row in tmp :
        xx2.append(float(row[0]))
        kk2.append(float(row[-2]))
        yy2.append(float(row[-1]))

xx2, yy2, kk2 = np.array(xx2), np.array(yy2), np.array(kk2)
conv_xx2 = xx2[mean_range:-mean_range-1]
conv_yy2 = convoluate(abs(yy2), mean_range)

###mpl part
fig = plt.figure(figsize=(12,7))
grid = plt.GridSpec(1,2)
gig = fig.add_subfigure(grid[0]) ; gig.suptitle(r'Small values $\mathcal{O}(x^k)$')
hig = fig.add_subfigure(grid[1]) ; hig.suptitle(r'Asymptotic $\mathcal{O}(x^{-k})$')
grid = plt.GridSpec(3,1)

ax = gig.add_subplot(grid[0], ylabel=f'$J_{n}(x)$')
bx = gig.add_subplot(grid[1], ylabel='Difference', sharex=ax, yscale='log')
cx = gig.add_subplot(grid[2], xlabel='$x$', ylabel='# of iterations', sharex=ax)
dx = hig.add_subplot(grid[0], xscale='log', yscale='log')
ex = hig.add_subplot(grid[1], sharex=dx, yscale='log')
fx = hig.add_subplot(grid[2], xlabel='$x$', sharex=dx)

##ax
ax.plot(xx1, yy1, label='Calculated')
ax.plot(xx1, jv(n, xx1), ls='--', label='Scipy')

ax.legend()

##bx
bx.plot(xx1, abs(yy1 - jv(n, xx1)))

##cx
cx.plot(xx1, kk1)

##dx

# dx.plot(xx2, abs(yy2), label='Calculated')
# dx.plot(xx2, abs(jv(n, xx2)), ls='--', label='Scipy')
dx.plot(conv_xx2, conv_yy2, label='Calculated')
dx.plot(conv_xx2, convoluate(abs(jv(n, xx2)), mean_range), ls='--', label='Scipy')
dx.legend()

##ex
ex.plot(conv_xx2, convoluate(abs(jv(n, xx2) - yy2), mean_range))
# ex.plot(conv_xx2, abs(convoluate(abs(jv(n, xx2)), mean_range) - conv_yy2), ls='--', label='Scipy')

##fx
fx.plot(xx2, kk2)

##faim
fig_path = r'./Plots'
fig_name = r'comparison_iterations'

# plt.savefig(fr'{fig_path}/{fig_name}.png', dpi=300)
plt.show()
