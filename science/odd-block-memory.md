# Why every flag can be needed at odd lengths

A repetition syndrome leaves only **one binary decision**. Still, to attain the smallest possible probability of a wrong correction, the decoder can need space for **every incoming flag qubit** until it learns that syndrome. This happens even when the bit-flip prior is fixed, a classical record is free and the incoming flags suffer arbitrarily weak phase noise.

The result extends the [three-site example](mixed-flags.md) to all odd block lengths in a common parameter regime. It concerns exact optimality. A one-qubit decoder remains competitive at small noise.

## The memory law

Use the [repetition-code model](model.md). Independent physical bit flips have probability $`p`$. Write $`x_i=+1`$ for no flip and $`x_i=-1`$ for a flip. A flag starts in

```math
|f_{x_i}\rangle=\sqrt{\frac{1+c}{2}}|0\rangle
             +x_i\sqrt{\frac{1-c}{2}}|1\rangle .
```

Each flag undergoes an independent $`Z`$ error with probability $`\eta`$ before processing. An arbitrary joint early instrument retains a quantum register of dimension at most $`d`$ in each branch and an unlimited classical record. Only then does the exact adjacent parity syndrome reveal the pair $`\{x,-x\}`$. The goal is minimum mean logical error, counting all trials.

**Theorem.** Fix $`0\lt p,\eta\lt 1/2`$ with

```math
L=\log\frac{1-p}{p},\qquad M=\log\frac{1-\eta}{\eta},
\qquad M\gt 3L.
```

Outside a countable exceptional set of overlaps $`c\in(0,1)`$, **simultaneously for every odd length** $`n\ge 3`$, the minimum dimension for matching the all-flags optimum is $`d=2^n`$. For rational $`p,\eta`$ every transcendental $`c\in(0,1)`$ works. For example, take $`p=2/5`$, $`c=1/e`$ and any rational $`0\lt\eta\lt 8/35`$, including $`\eta=1/8`$.

At $`\eta=0`$ the [pure-state fusion](streaming-decoder.md) needs only one qubit and a site index. With incoming noise, the same one-qubit scheme loses at most $`\eta`$ in absolute logical error. The proof is [the same conditioning argument](mixed-flags.md#what-the-one-qubit-circuit-still-buys) for every length. Conditional on the physical signs and phase errors, fusion sees pure flags with the altered signs. Its transcript is independent of the altered word, so the selected site's phase error still has probability $`\eta`$. The ideal decision changes risk by at most this probability. Noise cannot improve the all-flags optimum.

The theorem gives no length-independent penalty at a specified tolerance. It leaves the exceptional overlaps and even lengths unresolved.

## Which decisions constrain the memory?

Let $`J(x)=\sum_i x_i`$, let $`\rho_x(c)`$ be the mixed product flag state and let $`\pi(x)`$ be the probability of the physical word. Define

```math
D_x(c)=\pi(x)\rho_x(c)-\pi(-x)\rho_{-x}(c),
\qquad P_x(c)=\mathbf{1}_{D_x(c)>0}.
```

We use only words with $`|J(x)|=1`$ or $`|J(x)|=3`$. For these pairs the differences are invertible, as shown below. A sign reversal complements the projector. There is one actual decision per pair.

For an invertible difference the unique optimal binary measurement is sharp, with effects $`P_x,I-P_x`$. Exact overall optimality requires optimality on every selected pair. Refine each early outcome to one Kraus operator $`K`$, giving the decoder the extra classical label. The positive and negative subspaces must remain distinguishable in each branch, hence $`P_x K^\dagger K(I-P_x)=0`$. This is the [commutant criterion](mixed-flags.md#from-decision-loss-to-a-commutator-bound), based on [Ballester, Wehner and Winter, Sec. V](../references/RELATED_WORK.md#mixed-flags-before-the-syndrome). The refined argument applies almost everywhere for continuous records.

Thus it suffices to show that the only matrices commuting with the selected projectors are scalars. Every nonzero branch then has $`K^\dagger K`$ proportional to the identity and needs output dimension at least $`2^n`$. Holding all flags attains this. The [quantitative bound](mixed-flags.md#from-decision-loss-to-a-commutator-bound) also gives a strict risk gap for every smaller dimension at each such fixed instance, using the least eigenvalue magnitude and commutator gain of the selected subfamily alone. Count one representative per syndrome in that bound.

## Start where the flags commute

In the tensor $`X`$ eigenbasis, label the coordinates by sign strings $`y`$. At $`c=0`$ the weighted differences are diagonal with entries

```math
d_y=2[p(1-p)\eta(1-\eta)]^{n/2}
\sinh\!\left(\frac{LJ(x)+M x\cdot y}{2}\right).
```

Indeed the conditional probability of a matching sign is $`1-\eta`$ and of an opposite sign is $`\eta`$. The dot product is odd. Hence the selected differences have no zero eigenvalues and their positive signs are exactly the tests $`x\cdot y\gt0`$.

In these coordinates let $`S`$ swap the two one-site labels. With $`F(c)=(\sqrt{I+cS})^{\otimes n}`$ the general difference satisfies

```math
D_x(c)=F(c)D_x(0)F(c).
```

This follows by rescaling the computational amplitudes by $`\sqrt{1+c},\sqrt{1-c}`$ before the phase error, which commutes with that rescaling. Congruence preserves nonsingularity for $`|c|\lt 1`$. Hence the positive spectral projectors are real analytic there, for example from the local resolvent contour enclosing only positive eigenvalues. Congruence need not preserve the eigenspaces.

### Separating individual words

Already the tests $`J(x)=1`$ distinguish every pair of basis words. Write $`n=2m+1`$. If $`A`$ is the set of plus positions of $`x`$ and $`U`$ the minus positions of $`y`$, the test is

```math
|A|=m+1,\qquad |A\cap U|\le\lfloor |U|/2\rfloor .
```

For nonempty proper $`U`$, a transposition preserves this truth table exactly when its two positions lie on the same side of $`U`$. To see the nontrivial direction, take a point inside and a point outside. Choose $`A`$ at equality, avoiding the inside point and including the outside point. There are enough positions since $`1\le |U|\le 2m`$. Swapping the two points changes the result. Thus the truth table determines the unordered partition. Complementary words have opposite answers, including the two constant words.

Choose a fixed linear combination of these projectors with coefficients given by distinct powers of two. At zero it is diagonal with simple spectrum. For sufficiently small $`c`$ it has a local analytic orthonormal eigenbasis $`e_y(c)`$ starting at $`|y\rangle`$. Indeed, apply its rank-one analytic spectral projections to the initial vectors and normalize. Those projections are polynomials in the combination at each fixed $`c`$, so they belong to the algebra generated by the tests.

To generate a matrix unit between two such basis vectors it suffices to sandwich a matrix in the algebra with a nonzero entry between the corresponding rank-one projections and rescale. We use commutators of tests as those matrices. A connected graph of nonzero entries suffices, by taking adjoints and products along paths.

## First-order links between nonconstant words

Subscripts on matrices in this section refer to the original $`X`$ eigenbasis. For words $`y,z`$ differing only at site $`i`$, the expansion of $`F`$ gives $`(D'_x)_{yz}=(d_y+d_z)/2`$ at zero. All other off-diagonal derivatives vanish. Differentiating $`P_x^2=P_x`$ and $`[D_x,P_x]=0`$ gives zero derivative within each sign sector and, across opposite signs,

```math
(P'_x)_{yz}=(P_{x,yy}-P_{x,zz})\frac{d_y+d_z}{2(d_y-d_z)}.
```

Choose $`x_i=+1`$ and $`\sum_{j\ne i}x_jy_j=0`$. The two signs then differ, with $`P_{x,yy}-P_{x,zz}=y_i`$. Substituting the diagonal entries gives

```math
(P'_x)_{yz}=\frac{\tanh(LJ(x)/2)}{2\tanh(M/2)} .
```

Suppose both words are nonconstant. Among the other $`2m`$ sites there are $`l`$ minus signs of $`y`$ with $`1\le l\le 2m-1`$. Choose exactly $`m`$ products $`x_j y_j`$ positive. If $`h`$ of those are on minus positions, $`J(x)=1+2l-4h`$. For odd $`l`$ take $`h=(l-1)/2,(l+1)/2`$, giving $`3,-1`$. For even $`l`$ take $`h=l/2,l/2+1`$, giving $`1,-3`$. Each choice is feasible since $`\max(0,l-m)\le h\le\min(l,m)`$.

The two resulting projectors have the same sign difference and distinct derivatives on this link since $`L\gt 0`$. Their commutator therefore has nonzero first derivative there. This holds in the moving basis too, since the commutator vanishes at zero. The single-site links connect all nonconstant words. Each nonempty proper minus set can be reduced to a singleton, and any two singletons connect through their union.

## Second-order links to the constant words

Take $`y`$ all plus and flip sites $`i,j`$ to obtain $`z`$. Choose two tests $`x,w`$ with $`J(x)=1,J(w)=3`$ and plus signs at both sites. This is possible already for three sites. For a test with sum $`r`$, write $`A,B,C`$ for the zero-overlap diagonal values at the start, either intermediate single flip and the end. Dropping a common positive factor, these are

```math
\sinh\!\left(\frac{Lr+M(r-2k)}2\right),\qquad k=0,1,2 .
```

Let $`\alpha_r,\gamma_r`$ be the first-order projector entries from start to intermediate and from intermediate to end. The signs are $`+,-,-`$ for the first test and $`+,+,-`$ for the second. Thus

```math
(\alpha_1,\gamma_1)=\left(\frac{A+B}{2(A-B)},0\right),\qquad
(\alpha_3,\gamma_3)=\left(0,\frac{B+C}{2(B-C)}\right),
```

where each expression uses its own test's diagonal values. In $`D`$ the coefficient of $`c^2`$ on the two-flip entry is $`(A+2B+C)/4`$. The two flips can occur on the left, one on each side in either order, or on the right in $`F D(0) F`$. Extracting the same order of $`[D,P]=0`$ gives the projector coefficient

```math
T_r=\frac{(A+2B+C)/4+\alpha_r(B+C)-\gamma_r(A+B)}{A-C}.
```

The $`c^2`$ coefficient of $`[P_x,P_w]_{yz}`$ is $`T_3-T_1+2\alpha_1\gamma_3`$. Both intermediate words contribute. Passing to the moving basis leaves this coefficient unchanged. Indeed, each basis derivative is supported on single flips by the simple-eigenvalue equation for the chosen linear combination. The commutator derivative also has only single-flip support. The only possible cross terms go through the two intermediates, where the commutator derivative on each link vanishes because one of the tests has equal signs and zero derivative on that link.

Put $`u=\tanh(L/2)`$, $`v=\tanh(3L/2)`$ and $`t=\tanh(M/2)`$. The first-order coefficients are $`\alpha_1=u/(2t)`$ and $`\gamma_3=v/(2t)`$. Expanding the hyperbolic sums in the two second-order coefficients gives

```math
f(a)=\frac{t^2a^2-t^2-ta+a^2}{4t^2(1-ta)},\qquad
T_1=f(u),\qquad T_3=-f(-v).
```

Combining the three contributions now gives

```math
T_3-T_1+2\alpha_1\gamma_3
=\frac{[t(1+uv)+u-v][(1+t^2)(u-v)-2t(1-uv)]}
{4t^2(tu-1)(tv+1)} .
```

For the all-minus starting word, negate both weighted differences. This complements both projectors, preserves the commutator and replaces $`L`$ by $`-L`$ in this computation. In both cases the first bracket is positive because $`t\gt |v|\gt |u|`$ and the two signed values have the same sign. The second is negative because

```math
\frac{|u-v|}{1-uv}=\tanh |L|\lt\tanh M=\frac{2t}{1+t^2}.
```

The denominator is negative. Both constant words therefore connect to nonconstant words for sufficiently small positive overlap. This finishes the matrix-unit construction at each fixed odd length near zero.

## One overlap for all odd lengths

The map $`X\mapsto([P_x(c),X])_x`$ on traceless matrices now has a nonzero maximal minor for some small positive overlap at each length. That minor is analytic on the entire open interval. Its zeros are isolated. Taking the union over all odd lengths excludes at most countably many overlaps.

For rational $`p,\eta`$ the entries of each $`D_x`$ are algebraic functions of $`c`$. So are the sign projectors. On an interval with constant eigenvalue multiplicities one can interpolate the values zero and one on the distinct negative and positive eigenvalues, which are algebraic roots of the characteristic polynomial. Such an interval exists by choosing a point with the maximal number of distinct eigenvalues and using continuity. Each nonzero analytic minor therefore satisfies a polynomial relation over the rationals in $`c`$ and the minor, with nonzero constant coefficient as a polynomial in the minor. Clear denominators and divide out any overall powers of the minor. Analytic continuation extends that relation throughout the interval $`(0,1)`$. Any zero must be a root of the nonzero constant-coefficient polynomial in $`c`$. This gives the stated transcendental choice.

## Several logical corrections at a fixed prior

Take independent odd blocks satisfying the theorem and score success only when the **whole correction tuple** is right. The minimum dimension is the product of the full flag dimensions. With pure flags one accumulator per block suffices instead.

To see why joint processing cannot lower the exact mixed-state cost, fix selected syndromes in all blocks. In one block let $`A,B`$ be the positive definite weighted hypotheses. The operator

```math
Y=(A+B+|A-B|)/2
```

dominates both, and its trace equals the optimal weighted success. The kernels of $`Y-A,Y-B`$ are the complementary sign spaces. Tensoring these upper bounds dominates every weighted product hypothesis and the product decision attains the trace bound.

For a chosen tuple let $`H_j`$ be its local hypothesis at block $`j`$. The positive contractions $`Y_j^{-1/2}H_jY_j^{-1/2}`$ have tensor eigenvalue one exactly on the tensor product of their eigenvalue-one spaces. Undoing the congruence gives

```math
\ker\left(\bigotimes_j Y_j-\bigotimes_j H_j\right)
=\bigotimes_j\ker(Y_j-H_j).
```

Equality in the trace bound forces each tuple effect to be supported on its corresponding kernel. These kernels are mutually orthogonal and complete, so the effects are exactly their projections. Summing over other outcomes gives each local sign test tensored with identities. Their algebras generate the full tensor product, forcing full coherent dimension as before. This covers independent repetition blocks under one product prior. The [general linear-syndrome problem](linear-syndromes.md) allows other code structures and losses.

[Finite checks](../verification/README.md#odd-block-lengths) · [Background and attribution](../references/RELATED_WORK.md#mixed-flags-before-the-syndrome)
