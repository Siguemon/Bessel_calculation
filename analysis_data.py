import matplotlib.pyplot as plt
from scipy.special import jv
import numpy as np
import csv
import sys

file = r'./data_bessel_asym.txt'

xx, yy = list(), list()
kk = list()
amp, cosine = list(), list()

with open(file, 'r') as tmp:
    next(tmp)

    spam = csv.reader(tmp, delimiter='\t', quotechar='|')

    for row in spam:
        xx.append(float(row[0]))

        # amp.append(float(row[1]))
        # cosine.append(float(row[2]))

        kk.append(int(row[-2]))
        yy.append(float(row[-1]))



xx, yy = np.array(xx), np.array(yy)
kk = np.array(kk)
amp, cosine = np.array(amp), np.array(cosine)


mask = (kk == 1)

xones, yones = xx[mask], yy[mask]
xtwos, ytwos = xx[~mask], yy[~mask]

###
fig = plt.figure(figsize=(10,5))
grid = plt.GridSpec(2,2)
ax = fig.add_subplot(grid[0,0], ylabel='$J_0(x)$')
bx = fig.add_subplot(grid[1,0], yscale='log', xlabel='$x$', ylabel='Difference', sharex=ax)
cx = fig.add_subplot(grid[:,1], xscale='log', yscale='log', xlabel='Amp difference', ylabel='Cosine difference', title='Correlation of difference terms')

#ax
ax.plot(xx, yy, label='Calculated')
# ax.plot(xx, amp, label='Amp')
# ax.plot(xx, cosine, label='Cosine')

n = int(sys.argv[1])
yy2 = jv(n, xx)
amp2 = np.sqrt(2/(np.pi * xx))
cosine2 = np.cos(xx - n * np.pi/2 - np.pi/4)

ax.plot(xx, yy2, label='True', ls='--')
# ax.plot(xx, amp2, label='True amp', ls='--')
# ax.plot(xx, cosine2, label='True cosine', ls='--')

# ax.plot(xones, yones, label='ones')
# ax.plot(xtwos, ytwos, label='twos')

ax.legend()

#bx
bx.plot(xx, abs(yy - yy2), label='Bessel')
# bx.plot(xx, abs(amp - amp2), label='Amp')
# bx.plot(xx, abs(cosine - cosine2), label='Cosine')

# bx.plot(xones, abs(yones - jv(n, xones)), label='ones')
# bx.plot(xtwos, abs(ytwos - jv(n, xtwos)), label='twos')

bx.plot(xx, np.ones(xx.size) * 1E-6, 'r--')
bx.text(xx[0], 1E-6, r'$\varepsilon$', ha='right', va='center')

bx.legend()

#cx
# cx.plot(abs(amp - amp2), abs(cosine - cosine2), 'o', alpha=1/4)

#end
fig.suptitle(r'$O(x)$ calculation of $J_0(x)$ for $\varepsilon=10^{-6}$')
plt.show()
# plt.savefig(r'./Plots/J_0_comparison_eps_1E-6.png', dpi=300)
