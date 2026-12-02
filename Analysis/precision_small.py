import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import numpy as np
import sys
from scipy.special import factorial

#this code to obtain the precision obtainable after $k$ terms, for $J_n(x)$
#Demands three projections

value_term = lambda x,n,k :  1/factorial(k) * 1/factorial(n+k) * (x/2)**(n+2*k)

x = np.linspace(0,20,11)
n = np.arange(5)
k = np.arange(1,101,10)

X,N,K = np.meshgrid(x,n,k)
V = value_term(X,N,K)


fig, AX = plt.subplots(2,3, figsize=(9,6))

AX = AX.reshape(6)

for (i,),ax in np.ndenumerate(AX):
    if i<5:
        # ax.contourf(k, x, V[i])
        im = ax.imshow(V[i], norm=LogNorm(vmin=1E-30, vmax=1E0), cmap='inferno')
        ax.set_title(i)
        ax.set_yticks([i for i,j in enumerate(x)], [f"{j:.0f}" for i,j in enumerate(x)])

fig.colorbar(im, ax=ax)



AX[5].set_axis_off()

plt.show()
