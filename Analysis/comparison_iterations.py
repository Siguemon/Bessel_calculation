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
class WrongUsage(Exception): pass
try :
    n = int(sys.argv[1])
    pathtofile_small = sys.argv[2]
    pathtofile_asym = sys.argv[3]
except :
    raise WrongUsage(fr"Usage : $ ./{sys.argv[0]} <int n> <path/to/small> <path/to/asym>")

### import & format data from the first file (small values)
xx1, yy1, kk1 = list(), list(), list()

with open(pathtofile_small) as csvfile:
    next(csvfile)
    tmp = csv.reader(csvfile, delimiter='\t', quotechar='|')
    for row in tmp :
        xx1.append(float(row[0]))
        kk1.append(float(row[1]))
        yy1.append(float(row[2]))

xx1, yy1, kk1 = np.array(xx1), np.array(yy1), np.array(kk1)

### import & format data from the second file (asymptotic development)
xx2, yy2, kk2 = list(), list(), list()

with open(pathtofile_asym) as csvfile:
    next(csvfile)
    tmp = csv.reader(csvfile, delimiter='\t', quotechar='|')
    for row in tmp :
        xx2.append(float(row[0]))
        kk2.append(float(row[-2]))
        yy2.append(float(row[-1]))

xx2, yy2, kk2 = np.array(xx2), np.array(yy2), np.array(kk2)

###mpl part
fig = plt.figure(figsize=(12,7))
grid = plt.GridSpec(1,2)
gig = fig.add_subfigure(grid[0]) ; gig.suptitle(r'Small values $\mathcal{O}(x^k)$')
gig2 = plt.figure(figsize=(6,7)) ; gig2.suptitle(r'Small values $\mathcal{O}(x^k)$') #for savefig
hig = fig.add_subfigure(grid[1]) ; hig.suptitle(r'Asymptotic $\mathcal{O}(x^{-k})$')
hig2 = plt.figure(figsize=(6,7)) ; hig2.suptitle(r'Asymptotic $\mathcal{O}(x^{-k})$') #for savefig
grid = plt.GridSpec(3,1)

ax = gig.add_subplot(grid[0], ylabel=f'$J_{n}(x)$')
ax2 = gig2.add_subplot(grid[0], ylabel=f'$J_{n}(x)$')
bx = gig.add_subplot(grid[1], ylabel='Difference', sharex=ax, yscale='log')
bx2 = gig2.add_subplot(grid[1], ylabel='Difference', sharex=ax, yscale='log')
cx = gig.add_subplot(grid[2], xlabel='$x$', ylabel='# of iterations', xscale='linear', yscale='log')
cx2 = gig2.add_subplot(grid[2], xlabel='$x$', ylabel='# of iterations', xscale='linear', yscale='log')
dx = hig.add_subplot(grid[0], xscale='log', yscale='log')
dx2 = hig2.add_subplot(grid[0], xscale='log', yscale='log')
ex = hig.add_subplot(grid[1], sharex=dx, yscale='log')
ex2 = hig2.add_subplot(grid[1], sharex=dx, yscale='log')
fx = hig.add_subplot(grid[2], xlabel='$x$', sharex=dx)
fx2 = hig2.add_subplot(grid[2], xlabel='$x$', sharex=dx)

##ax
ax.plot(xx1, yy1, label='Calculated')
ax2.plot(xx1, yy1, label='Calculated')
ax.plot(xx1, jv(n, xx1), ls='--', label='Scipy')
ax2.plot(xx1, jv(n, xx1), ls='--', label='Scipy')

ax.legend()
ax2.legend()

##bx
bx.plot(xx1, abs(yy1 - jv(n, xx1)))
bx2.plot(xx1, abs(yy1 - jv(n, xx1)))
bx.plot(xx1, 1E-15 * np.ones(xx1.size), 'r--')
bx2.plot(xx1, 1E-15 * np.ones(xx1.size), 'r--')

##cx
cx.plot(xx1, kk1)
cx2.plot(xx1, kk1)

##dx

dx.plot(xx2, abs(yy2), label='Calculated')
dx2.plot(xx2, abs(yy2), label='Calculated')
dx.plot(xx2, abs(jv(n, xx2)), ls='--', label='Scipy')
dx2.plot(xx2, abs(jv(n, xx2)), ls='--', label='Scipy')
# dx.plot(conv_xx2, conv_yy2, label='Calculated')
# dx2.plot(conv_xx2, conv_yy2, label='Calculated')
# dx.plot(conv_xx2, convoluate(abs(jv(n, xx2)), mean_range), ls='--', label='Scipy')
# dx2.plot(conv_xx2, convoluate(abs(jv(n, xx2)), mean_range), ls='--', label='Scipy')

dx.legend()
dx2.legend()

##ex
ex.plot(xx2, abs(jv(n,xx2) - yy2))
ex2.plot(xx2, abs(jv(n,xx2) - yy2))
ex.plot(xx2, 1E-15 * np.ones(xx2.size), 'r--')
ex2.plot(xx2, 1E-15 * np.ones(xx2.size), 'r--')

# ex.plot(conv_xx2, convoluate(abs(jv(n, xx2) - yy2), mean_range))
# ex2.plot(conv_xx2, convoluate(abs(jv(n, xx2) - yy2), mean_range))
# ex.plot(conv_xx2, 1E-15 * np.ones(conv_xx2.size), 'r--')
# ex2.plot(conv_xx2, 1E-15 * np.ones(conv_xx2.size), 'r--')

# ex.plot(conv_xx2, abs(convoluate(abs(jv(n, xx2)), mean_range) - conv_yy2), ls='--', label='Scipy')
# ex2.plot(conv_xx2, abs(convoluate(abs(jv(n, xx2)), mean_range) - conv_yy2), ls='--', label='Scipy')

##fx
fx.plot(xx2, kk2)
fx2.plot(xx2, kk2)

##faim
fig_path = r'../Plots'
fig_name = sys.argv[0].split('.')[0] #title of this prgm as pic name

fig.savefig(fr'{fig_path}/{fig_name}.png', dpi=300, transparent=1, bbox_inches="tight")
gig2.savefig(fr'{fig_path}/{fig_name}_small.png', dpi=300, transparent=1, bbox_inches="tight")
hig2.savefig(fr'{fig_path}/{fig_name}_asym.png', dpi=300, transparent=1, bbox_inches="tight")
plt.show()
