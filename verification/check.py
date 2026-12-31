import numpy as np
from math import factorial as f

checks = 0
for n in range(1, 8):
    d = n+1
    s = n/2
    m = np.arange(d)-s
    z = np.diag(m)
    a = np.diag(np.sqrt((s-m[:-1])*(s+m[:-1]+1)), -1)
    h = np.kron(z,z)+(np.kron(a,a.T)+np.kron(a.T,a))/2
    val, U = np.linalg.eigh(2*h+2*s*(s+1)*np.eye(d*d))
    L = np.rint(np.sqrt(val+0.25)-0.5).astype(int)
    for k in (0, 1, 3, n, 2*n+1):
        w = np.array([f(k)*f(k+1)/(f(k-l)*f(k+l+1)) if l <= k else 0 for l in L])
        W = (U*w)@U.T
        gamma = W.reshape(d,d,d,d).transpose(0,3,2,1).reshape(d*d,d*d)
        norm = np.max(abs(np.linalg.eigvalsh(gamma)))
        assert abs(norm-(k+1)/(n+k+1)) < 1e-11
        checks += 1
print("Filter norm checks", checks)
