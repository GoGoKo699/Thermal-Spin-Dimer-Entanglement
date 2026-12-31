# Thermal law and a separable approximation

[Overview](../README.md) · [Science guide](README.md) · [Finite test](../verification/README.md)

The Hamiltonian $`\mathbf S_A\cdot\mathbf S_B`$ differs from half the squared total angular momentum by a constant. At temperature $`T=cS`$, fixed $`c>0`$, the Gibbs state ρ is scalar on each L sector with probability


```math
p_L=(2L+1)e^{-x_L/c}/Z_n,\qquad
x_L=L(L+1)/n .
```


For either separable states or states with positive partial transpose (PPT), minimize the quantum relative entropy $`D(\rho^{\otimes m}\Vert\tau)`$ over the comparison class across the two laboratories. Divide by m and take its limit for the regularized value. The limit exists by subadditivity. We bound every m simultaneously.

On compact x intervals, Riemann sums give $`Z_n/n\to c`$ and x converges in law to an exponential variable of mean c. The tails are uniformly integrable for any fixed polynomial in x, by comparison with the exponential integral. For $`k/n\to 1/a`$, fixed $`a>0`$, the product of successive ratios gives $`w_k(L)=e^{-a x_L}+o(1)`$ uniformly on compact x intervals.

## Lower bound even with PPT correlations

Measure every copy's L. Data processing for relative entropy followed by the classical variational inequality with positive product test $`\prod_i(w_k(L_i)+\eta)`$ yields


```math
\frac{D(\rho^{\otimes m}\Vert\tau)}m
\ge \sum_L p_L\ln(w_k(L)+\eta)
-\ln\left(\frac{k+1}{k+n+1}+\eta\right).
```


The inequality follows by normalizing the comparison probabilities reweighted by the test and using nonnegativity of classical relative entropy. The normalization bound follows from the [partial transpose norm](filter.md) and the triangle inequality applied to $`W_k+\eta I`$. No independence of τ is needed.

First take n large at fixed positive η, then send η to zero. The expectation converges by bounded convergence at fixed η and then monotone convergence after subtracting from a constant. The lower bound becomes $`\ln(1+a)-ac`$. For $`c\lt 1`$ choose $`a=1/c-1`$, giving $`c-1-\ln c`$. For higher temperatures use nonnegativity.

## Matching product mixtures

Twirling a product under common rotations gives a separable invariant state. For the product $`|S,S\rangle|S,-S+\ell\rangle`$, its total-spin probabilities are


```math
q_L^{(\ell)}=q_L^{(0)}
\frac{(L+\ell)!}{(L-\ell)!\,\ell!}
\frac{(n-\ell)!}{n!},
\quad q_L^{(0)}=\frac{2L+1}{n+1}w_n(L),
```


with zero weight when $`L\lt \ell`$. This is the Clebsch–Gordan factorial formula with the first spin at highest weight, where only one summand survives. For fixed ℓ the ratio tends on compact x intervals to $`x^\ell/\ell!`$, uniformly, by polynomial expansion.

The relative entropy against the antiparallel twirl equals $`D(p\Vert q^{(0)})`$ since both states are scalar on irreps. Its limit is


```math
-\ln c+\mathbb E[X-X/c]=c-1-\ln c,
\qquad X\sim{\rm Exp}(\text{mean }c).
```


To justify averaging the logarithm, $`-\ln w_n(L)\le C x_L`$. For $`L\le n/2`$ sum the logarithms of successive ratios using $`\ln(1+y)\le y`$. For larger L the final inverse weight is bounded by $`2^{2n+1}`$ and $`x_L\ge n/4`$. This proves uniform integrability and settles $`c\le1`$.

For $`c>1`$ mix these twirls with probabilities $`c^{-1}(1-1/c)^\ell`$, assigning the tail above a fixed cutoff M to ℓ zero. For n at least M this is a separable state. Relative to the antiparallel probabilities its ratio converges at fixed M to


```math
R_M(x)=(1-1/c)^{M+1}
+\frac1c\sum_{\ell=0}^M
\frac{[(1-1/c)x]^\ell}{\ell!}.
```


The expected logarithm converges for fixed M because the ratio is bounded below by $`1/c`$ and above by a fixed polynomial in $`1+x`$ for large n. Now send M to infinity. The limit is $`e^{(1-1/c)x}/c`$, with logarithms dominated by a constant plus x. The resulting entropy subtraction exactly cancels $`c-1-\ln c`$. Products of these separable competitors work for every m.

The two bounds squeeze both single-copy and regularized quantities to the same limit. The result does not equate relative entropy to distillable entanglement or characterize finite-spin PPT states.

[Sources and comparisons](../references/README.md)
