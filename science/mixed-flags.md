# Mixed incoming flags and exact decoder memory

A single qubit suffices to preserve the ideal delayed-syndrome decision on pure repetition-code flags. For a concrete three-site code, arbitrarily weak independent phase flips on the *incoming* flags change the exact memory cost to three qubits. Keeping one or two qubits still loses only an amount proportional to the phase-flip probability. This concerns noise before compression. The [storage-noise result](noise.md) concerns noise after or between fusion steps.

The [odd-block memory law](odd-block-memory.md) extends the exact obstruction to every odd length for a common set of parameters. The finite certificate below additionally supplies an explicit risk penalty at a specified rational overlap.

## Model and result

Take three independent physical bit flips of probability $`p=2/5`$. The known flag for bit $`b`$ starts in $`|f_b\rangle=(2|0\rangle+(-1)^b|1\rangle)/\sqrt5`$. Each flag independently undergoes a Pauli $`Z`$ with probability $`\eta`$ before reaching the decoder. Given the physical error word $`x`$, its flag state is the product of the corresponding matrices

```math
\rho_b(\eta)=\frac15
\begin{pmatrix}
4&2(-1)^b(1-2\eta)\\
2(-1)^b(1-2\eta)&1
\end{pmatrix}.
```

As in the [pure model](model.md), the decoder receives the exact adjacent parity syndrome after the early instrument. Allow any joint instrument on the three flags, unlimited classical storage and output quantum dimension at most $`d`$ in every branch. Given the syndrome and the retained record, the decoder chooses the logical bit correction. Let $`R_d(\eta)`$ be the infimal logical error, and let $`R_{\mathrm{wait}}(\eta)=R_8(\eta)`$ be the all-flags optimum.

For all sufficiently small positive $`\eta`$, the exact optimum requires dimension eight. The one- and two-qubit penalties satisfy

```math
2.5\times10^{-4}\,\eta
\lt R_d(\eta)-R_{\mathrm{wait}}(\eta)\le\eta
\qquad (d\in\{2,4\}).
```

At the separate finite point $`\eta=1/8`$, any decoder with $`d\le4`$ loses more than $`1.3\times10^{-5}`$ in absolute logical-error probability. At $`\eta=0`$ the existing [fusion instrument](streaming-decoder.md) attains the waiting optimum with one qubit. The result compares fixed-prior decisions at the same syndrome and error law.

## From decision loss to a commutator bound

For each syndrome $`s`$, choose one compatible word $`r_s`$ and let $`\bar r_s`$ be its complement. Write $`D_s=a_s\rho_{r_s}-b_s\rho_{\bar r_s}`$, where $`a_s,b_s`$ are their **joint** prior weights, not the priors renormalized within the syndrome. Thus the waiting error is

```math
R_{\mathrm{wait}}=\frac12\sum_s(a_s+b_s-\lVert D_s\rVert_1).
```

For invertible $`D_s`$, let $`P_s=\mathbf{1}_{D_s>0}`$ and $`Q_s=I-P_s`$. Put $`\delta=\min_s\sigma_{\min}(D_s)`$. If an early branch is refined to a single Kraus matrix $`K`$, let $`A=K^\dagger K`$ and $`t=\mathrm{Tr}A`$. Let $`M`$ be the late effect for choosing $`r_s`$ in this branch. The logical error excess contributed by this branch and syndrome is at least $`\delta e_s`$, where

```math
e_s=\lVert\sqrt{I-M}KP_s\rVert_F^2+\lVert\sqrt M KQ_s\rVert_F^2.
```

Indeed, the positive part of $`D_s`$ puts weight at least $`\delta`$ on $`P_s`$ and the negative part puts weight at least $`\delta`$ on $`Q_s`$. The Holevo–Helstrom error formula makes the lost signed decision weight exactly the sum of these two types of mistakes, with their respective eigenvalue weights.

Split $`P_s A Q_s=(KP_s)^\dagger KQ_s`$ through the two complementary effects. The two product-norm bounds sum to at most $`\sqrt{(t-e_s)e_s}`$ by Cauchy–Schwarz. Since $`A`$ is Hermitian, the two off-diagonal blocks of $`[A,P_s]`$ have equal Frobenius norm. Consequently,

```math
\lVert[A,P_s]\rVert_F^2\le 2t e_s.
```

Define the commutator gain $`\kappa`$ as the least singular value of $`X\mapsto([X,P_s])_s`$ on the traceless matrix subspace, using Frobenius norms. A positive gain holds exactly when the common commutant consists of scalars. If the input dimension is $`D`$, then

```math
\sum_s\lVert[A,P_s]\rVert_F^2
\ge\kappa^2\lVert A-tI/D\rVert_F^2
\ge\kappa^2t^2(1/d-1/D),
```

because $`\mathrm{rank}\,A\le d`$. Drop zero-weight branches, divide by $`2t`$, and sum branches using $`\sum_Kt=D`$. This proves the fixed-prior loss bound

```math
\boxed{\ R_d-R_{\mathrm{wait}}\ge
\frac{\delta\kappa^2}{2}(D/d-1)\ }.
```

Refinement gives the decoder extra classical information and preserves the maximum quantum dimension, so a lower bound after refinement holds for the original instrument. For continuous outcomes use the finite-dimensional instrument's Choi density with respect to its scalar trace measure and refine the density pointwise. The same argument integrates over that measure. At zero loss each Kraus effect must commute with all sign projectors. Their matrix-algebra decomposition gives the exact largest-simple-block memory rule from [Ballester, Wehner and Winter, Sec. V](../references/RELATED_WORK.md#mixed-flags-before-the-syndrome). The inequality above quantifies the loss for a scalar commutant.

## Finite and vanishing-noise certificates

At $`\eta=1/8`$, the two local flag matrices are $`\begin{pmatrix}8&\pm3\\\pm3&2\end{pmatrix}/10`$. The [integer certificate](../verification/README.md#mixed-incoming-flags) establishes $`\delta>0.000499`$ and $`\kappa>0.2319`$ for the four weighted differences. Inserting $`D=8`$ into the loss bound yields the finite result.

To treat a neighborhood of zero, let $`E_s=D_s(0)`$ and $`N_s`$ be the orthogonal projection onto its kernel. The two pure product flags differ at every site, so each $`E_s`$ has one positive and one negative eigenvalue, with a six-dimensional kernel. Define the Hermitian matrix

```math
B_s=E_s+N_s D_s'(0) N_s.
```

The certificate shows that the least eigenvalue magnitude among the $`B_s`$ exceeds $`0.00999`$ and the positive-projector commutator gain exceeds $`0.2449`$. Both are statements about four fixed rational matrices.

For sufficiently small $`\eta`$, the spectral projection of $`D_s(\eta)`$ onto the cluster near zero is analytic by a resolvent contour around that cluster. It converges to $`N_s`$. Restrict the product of that projection with $`N_s`$ to $`\mathrm{ran}(N_s)`$ and take its polar isometry $`V_s(\eta)`$. Since $`E_sN_s=N_s E_s=0`$, differentiation gives

```math
V_s(\eta)^\dagger D_s(\eta) V_s(\eta)
=\eta\big(N_sD_s'(0)N_s\big)|_{\mathrm{ran}(N_s)}+O(\eta^2).
```

The gapped nonzero spectrum of $`E_s`$ retains its sign. The small cluster's positive projector limits to the positive projector of the compressed derivative, since that derivative is invertible on the kernel. Hence the whole sign projector limits to $`\mathbf{1}_{B_s>0}`$. Continuity gives $`\delta(\eta)>0.009\eta`$ and $`\kappa(\eta)>0.24`$ for all sufficiently small positive $`\eta`$. The loss bound is then positive for every $`d\lt 8`$ and exceeds $`2.5\times10^{-4}\eta`$ for $`d\le4`$.

For reproducibility, the verifier builds each matrix from the four complementary pairs with first representative bit zero. Differentiating the product of the three independent flag states gives a sum over one toggled flag at a time. For the kernel projection, the two unnormalized pure product vectors have squared norms $`125`$ and inner product $`27`$, so their rational Gram matrix has determinant $`125^2-27^2`$.

## What the one-qubit circuit still buys

Condition on the three independent flag phase flips $`z_i`$. The existing fusion acts on the pure flags for the word $`x\oplus z`$. The full meter transcript is independent of that word, and its final retained index $`i`$ identifies the sign $`(-1)^{x_i\oplus z_i}`$. The syndrome-dependent orientation removes the known representative contribution to $`x_i`$ but leaves the independent flip $`z_i`$. Thus the circuit reduces these incoming errors exactly to a single final dephasing channel of parameter $`\eta`$ on the ideal accumulator.

The optimal late readout on that accumulator is the [noisy Helstrom decision](noise.md#final-storage-dephasing). Its excess over the pure waiting optimum is at most $`\eta`$, since the pre-noise measurement applied after the channel changes the error by at most the probability of the single retained sign flip. The mixed waiting optimum is at least the pure waiting optimum by data processing. This proves the upper bound and explains why approximate performance varies continuously while the exact memory requirement changes.
