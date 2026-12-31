# An angular-momentum filter that survives tensor powers

[Overview](../README.md) · [Science guide](README.md) · [Next](temperature.md)

Let $`n=2S`$. On two spin-S spaces write $`P_L`$ for the total angular momentum L projector of rank $`2L+1`$. For integer $`k\ge0`$ define


```math
W_k=\sum_{L=0}^n w_k(L)P_L,\quad
w_k(L)=\frac{k!(k+1)!}{(k-L)!(k+L+1)!}
```


for $`L\le k`$, with weight zero otherwise. These positive contractions obey


```math
\|W_k^\Gamma\|_\infty=\frac{k+1}{k+n+1},
```


where Γ transposes the second spin in the magnetic basis. The norm controls correlations across copies. For any state τ positive after partial transpose on all second spins,


```math
{\rm Tr}(\tau W_k^{\otimes m})
\le \left(\frac{k+1}{k+n+1}\right)^m.
```


Indeed transpose both factors inside the trace and use positivity and unit trace of the transposed state.

## Why the largest-spin sector controls the norm

Realize each spin as the symmetric space of n qubits. Take $`2n+2k`$ qubits in the normalized total singlet projector, discard the last $`2k`$ and compress the two remaining groups to symmetric spaces. This gives a positive multiple of $`W_k`$. To see this, the discarded spins contain


```math
\binom{2k}{k-L}-\binom{2k}{k-L-1}
```


copies of spin L by subtracting neighboring magnetization counts. Each couples to its matching retained irrep by a single singlet. Its partial trace gives $`P_L/(2L+1)`$, yielding the factorial ratio after rescaling.

The normalized singlet projector is also the uniform average over pure products of singlets on perfect qubit matchings. Every term lies in the singlet subspace, and permutation invariance makes the average scalar there by Schur–Weyl duality. After discard, each retained pair contributes its singlet projector and each unmatched retained spin a maximally mixed state. Any pair internal to a retained group is killed by symmetric compression.

Transpose the second group, then conjugate it by a π rotation about y. These operations pass through symmetric compression, whose magnetic basis consists of real symmetric weight vectors. Each crossing singlet projector becomes one half the qubit swap, and identities stay fixed. Consequently the resulting matrix B is entrywise nonnegative. This is a statement about entries, not eigenvalues.

Time reversal intertwines the complex conjugate rotation representation with the original one. Thus B still commutes with simultaneous rotations, making it scalar on every total-spin irrep. In each fixed total magnetization sector, the maximal-spin vector has strictly positive coordinates, as follows by repeatedly lowering the fully polarized vector. Its eigenvalue equals the spectral radius of that sector by the nonnegative matrix theorem, or directly by rescaling rows and columns by its coordinates to get constant row sums. This proves that even negative eigenvalues cannot enlarge the norm.

## Evaluating the eigenvalue

The highest-weight expectation of B is the expectation of $`W_k`$ on oppositely polarized spins. Their L-probability from the extreme-weight Clebsch–Gordan coefficient is $`(2L+1)w_n(L)/(n+1)`$. Hence we need the sum of $`(2L+1)w_n(L)w_k(L)`$. Put


```math
A_L=\frac{(n+L+1)(k+L+1)}{n+k+1}
w_n(L)w_k(L).
```


The summand equals $`A_L-A_{L+1}`$ by taking successive factorial ratios. Telescoping and dividing by $`n+1`$ gives the claimed norm.

[Sources and comparisons](../references/README.md)
