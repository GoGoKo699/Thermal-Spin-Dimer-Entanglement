# Reproduce the finite calculation

The check diagonalizes the physical two-spin Hamiltonian, forms the filter by functional calculus and partially transposes its matrix. It compares the largest absolute eigenvalue with the ratio for several cutoffs, including zero and values below the spin dimension. The test is independent of the matching expansion. It does not test regularization or an infinite-spin limit.

Use Python 3.11 or later with assertions enabled. Run from the root of this repository.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output, allowing for rounding in final digits

```text
Filter norm checks 35
```

[Calculation](check.py) · [Assumptions and analytical proofs](../science/README.md)
