# Reproduce the finite checks

From the repository root, run the following command with Python 3.10 or newer. The script uses only the standard library.

```sh
python verification/run_all.py
```

The script verifies completeness of the fusion instrument, the label-independent branch probabilities, and the phase carried by each branch. It then enumerates fusion histories and compares their aggregate minimum logical error with the error computed from the full product flags. The examples include unequal overlaps, correlated priors, an error string with zero prior, and a balanced case where an early collective measurement attains the optimum.

The four-flag benchmark uses independent bit-flip probability $`p=1/4`$ and single-flag overlap $`c=0.99`$.

| Quantity | Result |
|---|---:|
| Optimum using one retained qubit | $`0.122599192080`$ |
| Error of a feasible zero-memory policy | $`0.126935131109`$ |
| Absolute cross-Gram norm for the two witness syndromes | $`1.101099216498`$ |
| Certified excess error of every zero-memory policy | Greater than $`2.5\times 10^{-6}`$ |
| Final phase-flip probability covered by the strict separation | Up to $`1.9\times 10^{-5}`$ |

The zero-memory policy in the table fuses the flags and measures the final qubit in the $`X`$ basis before the syndrome arrives. Its error is an upper bound on the optimum with zero retained qubits. The script computes the cross-Gram norm independently from the flag amplitudes. It also checks the rational inequalities that certify the [early-readout lower bound](../science/early-readout.md) and the [phase-noise threshold](../science/noise.md).

## Mixed incoming flags

The same command also checks the [three-site model](../science/mixed-flags.md) with independent site phase flips. To check this result on its own, run:

```sh
python verification/check_mixed_flags.py
```

The script constructs all four prior-weighted Holevo–Helstrom differences at phase-flip probability 1/8 and the four rational matrices controlling the positive-projector limit at zero noise. The signed spectral matrices are proposed by integer matrices. All certificates use exact integer arithmetic, including fraction-free Sylvester tests. The finite example gives a strict two-qubit excess-risk bound of 0.000013. The limit certificates imply a lower bound of 0.00025 times the phase-flip probability for sufficiently weak noise.

Let the symmetric sign proposal be `S` and let `H` be the target difference or limiting matrix. The checks establish `(HS+SH)/2 > J I`, an involution defect with Frobenius norm below 0.000001, and a commutator defect with Frobenius norm below 0.00000001. On an eigenvector of `H`, the first bound and the norm bound on `S` give eigenvalue magnitude at least `J/sqrt(1.000001)`. Thus the magnitude exceeds 0.000499 in the finite case and 0.00999 in the limiting case.

Across the positive and negative subspaces of `H`, the `S` off-diagonal entries are bounded by dividing the commutator entries by eigenvalue differences. The off-diagonal Frobenius norm is below 0.0000101 using the smaller certified spectral gap. The two diagonal blocks of `S` are respectively positive and negative definite. For the positive block, the positive Jordan product gives this by the integral solution of the Lyapunov equation. Apply the same argument to the negatives of both matrices on the negative block. The diagonal part's involution defect is bounded by the checked defect plus the square of the off-diagonal norm. This places each diagonal block within 0.000001001 in combined Frobenius norm of its respective signed identity block. The full signed error is below 0.00002. Projecting to `(I+S)/2` and stacking four commutators changes the gain by less than 0.00004.

The rounded gain is bounded by checking the commutator Gram matrix after lifting the scalar direction with a positive rank-one term. The two rounded gains exceed 0.232 and 0.245, so the true gains exceed 0.2319 and 0.2449. The science page proves the risk inequality and its transfer to actual small phase-flip probability.

## Odd block lengths

The main command includes the [odd-block checks](verify_odd_block_memory.py). To run them separately, use

```sh
python verification/verify_odd_block_memory.py
```

| Length | Distinct sign patterns | Single-flip links between nonconstant words |
|---:|---:|---:|
| 3 | 8 | 6 |
| 5 | 32 | 70 |
| 7 | 128 | 434 |
| 9 | 512 | 2286 |

The program enumerates the truth tables and checks that each interior link admits two distinct test sums. Each constant word needs a different calculation. Starting from the site density matrices in the $`X`$ basis, it computes both paths across a two-site flip and checks the second-order commutator against the factored expression in the [proof](../science/odd-block-memory.md#second-order-links-to-the-constant-words). The rational test pairs $`(p,\eta)`$ are $`(2/5,1/8)`$, $`(1/4,1/50)`$ and $`(3/7,1/4)`$. The finite checks do not certify arbitrary lengths, analytic continuation or the product decision argument. These follow from the written proof.

## Exact erasure flag memory

For [exact erasure flag memory](../science/erasure-flag-memory.md), run the conflict-graph and storage checks in [Quantum-Erasure-Flag-Compression](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression/blob/99df72e22d13be64c1d2358aca07d4ef742970f6/verification/README.md).

## Five-qubit sister benchmark

The [five-qubit verification](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/verification/README.md) checks the location–Pauli counts and the early and late scores. The [unrestricted certificate](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/verification/certify_decagon_optimum.py) covers the finite inequalities in the optimization over all ten states and joint recovery. These checks belong to the separate monitor-designed example.
