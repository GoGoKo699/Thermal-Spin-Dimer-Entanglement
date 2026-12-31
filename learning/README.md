# Learning path for the entanglement left in a hot spin dimer

R. Horodecki, P. Horodecki, M. Horodecki and K. Horodecki, [Quantum entanglement](https://arxiv.org/pdf/quant-ph/0702225), version 2, relative entropy discussion at equation (166) and the discussion of partial transposition.

The first twelve steps connect a dimer measurement to an entanglement measure. Eighteen more explain why a special observable and a family of classical preparations give the same answer.

Each step builds on the preceding one unless it names a different starting point. The linked page gives the scientific argument behind each goal.

## Background

**M01 · How does one specify a spin?** Count magnetic states at fixed spin. [Source](../references/README.md#educational-source)

**M02 · Which observable is shared?** Add the two angular momenta. [Source](../references/README.md#educational-source)

**M03 · What does isotropic exchange measure?** Rewrite the dot product in terms of total spin. [Source](../references/README.md#educational-source)

**M04 · How many states share an energy?** Identify the multiplicity of each L. [Source](../references/README.md#educational-source)

**M05 · Which operations are local?** Separate a common random rotation from an interaction. [Source](../references/README.md#educational-source)

**M06 · Which states are separable?** Recognize random local preparations. [Source](../references/README.md#educational-source)

**M07 · What does partial transpose change?** Transpose matrix units in one laboratory. [Source](../references/README.md#educational-source)

**M08 · Why is PPT a useful relaxation?** Test a product and its convex mixtures. [Source](../references/README.md#educational-source)

**M09 · What does relative entropy measure?** Interpret a distance from a comparison class. [Source](../references/README.md#educational-source)

**M10 · How can a measurement help?** Lower-bound a quantum optimization by classical distributions. [Source](../references/README.md#educational-source)

**M11 · What does regularization allow?** Permit correlations among all copies on each side. [Source](../references/README.md#educational-source)

**M12 · Which inequalities are needed?** Combine a PPT lower bound and a separable upper bound. [Source](../references/README.md#educational-source)

## The argument

**M13 · How can a large spin be represented?** Compress a group of qubits to its symmetric subspace. [Derivation](../science/filter.md)

**M14 · What remains after discarding a singlet environment?** Match angular momenta and count magnetic degeneracies. [Derivation](../science/filter.md)

**M15 · How does the factorial filter emerge?** Subtract neighboring multiplicities and normalize the lowest sector. [Derivation](../science/filter.md)

**M16 · Why can one average matchings?** Use permutation invariance in the total singlet space. [Derivation](../science/filter.md)

**M17 · Which pairings vanish?** Test an internal antisymmetric pair against symmetric compression. [Derivation](../science/filter.md)

**M18 · What happens to a crossing pair?** Turn its projector into a rescaled swap. [Derivation](../science/filter.md)

**M19 · What makes the entries nonnegative?** Track the basis through the compression. [Derivation](../science/filter.md)

**M20 · Why does maximal spin matter?** Find a positive vector in every magnetic sector. [Derivation](../science/filter.md)

**M21 · How is the norm calculated?** Evaluate an extreme product expectation and telescope. [Derivation](../science/filter.md)

**M22 · Why can many-copy correlations be allowed?** Bound the tensor power after transposition. [Derivation](../science/filter.md)

**M23 · Which scaling keeps a finite thermal law?** Relate the spin degeneracy to an exponential density. [Derivation](../science/temperature.md)

**M24 · Why add a small identity?** Keep the logarithmic score finite at every energy. [Derivation](../science/temperature.md)

**M25 · How is the lower bound optimized?** Relate the test decay to the inverse temperature. [Derivation](../science/temperature.md)

**M26 · What can two opposite spins simulate?** Compare their L distribution with the thermal law. [Derivation](../science/temperature.md)

**M27 · Which rare sectors need control?** Bound the log of the final factorial ratio. [Derivation](../science/temperature.md)

**M28 · What broadens the distribution above the boundary?** Mix finite magnetic defects with geometric weights. [Derivation](../science/temperature.md)

**M29 · Why do the bounds agree after regularization?** Use one-copy competitors and all-copy tests. [Derivation](../science/temperature.md)

**M30 · What does the crossover mean?** Distinguish an asymptotic entropy threshold from exact separability. [Derivation](../science/temperature.md)

## From the source to the result

In the review, relative entropy compares the state with every separable alternative. Start with the simpler task of measuring total spin. The twirled states make this classical reduction exact for the upper bound. For the lower bound only an inequality is available. A bounded function of total spin controls all PPT alternatives at once because its partially transposed norm multiplies under tensor products. This is where the magnetic structure of the dimer enters the abstract distance measure.

[Overview](../README.md) · [Scientific account](../science/README.md) · [Finite calculation](../verification/README.md)
