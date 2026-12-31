# The entanglement left in a hot spin dimer

**A pair of antiferromagnetically coupled spins can grow arbitrarily large while retaining a finite amount of entanglement at a temperature proportional to the spin.** Its asymptotic relative entropy of entanglement is


```math
f(c)=
\begin{cases}
c-1-\ln c,&0\lt c\lt 1,\\
0,&c\ge1 ,
\end{cases}
\qquad c=T/S .
```


The exchange constant and Boltzmann constant equal one. The answer in nats holds for a single pair and after regularization over arbitrarily many copies, even when the comparison set is enlarged to states with positive partial transpose.

An energy witness suggests the scale. The issue is whether correlated approximations over many copies can drive the cost lower. A family of spin filters bounds every such approximation. A mixture of almost oppositely polarized spins reaches the bound. Vanishing relative entropy in the limit leaves open exact separability at each finite spin.

## Where to start

1. [An angular-momentum filter that survives tensor powers](science/filter.md)
2. [Thermal law and a separable approximation](science/temperature.md)

[Scientific account](science/README.md) · [30 milestones and source bridge](learning/README.md) · [Related work and bibliography](references/README.md)

Run `python3 verification/check.py` at the repository root. The [verification guide](verification/README.md) describes the finite calculation and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
