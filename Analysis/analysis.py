import matplotlib.pyplot as plt
import numpy as np
from scipy.special import factorial

func = lambda x,n,k : (n+2*k) * np.log(x/2) - np.log(factorial(k)) - np.log(factorial(k+n))

X = np.linspace(1, 1E2, 51)
N = np.arange(5)
K = np.arange(1,1+100)

xx,nn,kk = np.meshgrid(X,N,K)

Z = func(xx,nn,kk)


###
fig, AX = plt.subplots(2,3, figsize=(9,6))


for n, ((i,_), ax) in zip(N, np.ndenumerate(AX.reshape(6,1))):
    ax.set_title(n)
    ax.pcolormesh(X,K,Z[:,i,:])
    

plt.show()
