# Related work

The decoder concerns classical Pauli bit flips accompanied by calibrated, partly informative quantum flags. The side information is an exact delayed syndrome. The cost of interest is coherent width across that cut, with classical storage and postprocessing available.

## Discrimination with later information

Ballester, Wehner and Winter formulated state discrimination when extra information arrives after a measurement or after a quantum-memory bound applies. Carmeli, Heinosaari and Toigo showed that early and late guessing probabilities coincide exactly when suitable optimal measurements for the subensembles are jointly measurable. A stabilizer syndrome is a concrete choice of subensemble in this framework. The [four-flag certificate](../science/early-readout.md) supplies an incompatibility calculation and a finite error bound within the repetition-code model. [Ballester, Wehner and Winter, IEEE Trans. Inf. Theory 54, 4183 (2008)](https://arxiv.org/abs/quant-ph/0608014) · [Carmeli, Heinosaari and Toigo, Phys. Rev. A 98, 012126 (2018)](https://doi.org/10.1103/PhysRevA.98.012126)

Acín and coauthors attain the binary collective optimum using adaptive individual measurements when the two hypotheses are known. With a repetition syndrome supplied before readout, local relabeling makes the two hypotheses known. In the early-readout comparison the local policy must be chosen before that relabeling is known. [Acín et al., Phys. Rev. A 71, 032338 (2005)](https://doi.org/10.1103/PhysRevA.71.032338)

## Quantum belief propagation and compression

Renes’s pure-state variable-node convolution combines two states with the same known input label and multiplies their overlaps. The check node processes an unknown parity as a mixture. Piveteau and Renes generalize optimal pure-state decoding on suitable graphs. Their recent subspace-decoding primitive groups Fourier coordinates by a linear image and conditionally uncomputes nuisance registers for a specified subspace decoding problem. These results supply close constructions and an efficient decoding framework. [Renes, New J. Phys. 19, 072001 (2017), Eqs. (4)–(8)](https://arxiv.org/abs/1607.04833) · [Piveteau and Renes, Quantum 6, 784 (2022)](https://doi.org/10.22331/q-2022-08-23-784) · [Piveteau and Renes, arXiv:2509.19441v1 (2025), Def. 3.2 and Lemma 3.1](https://arxiv.org/html/2509.19441v1)

Here the error label lies in an affine syndrome class that is still unknown at the cut. Conditioning a pure-state fusion on equality of its two inputs would require the missing parity. In the simplest case of two equally noisy flags, grouping the Fourier coordinates by parity and measuring one raw nuisance coordinate leaves a sign encoded with the single-flag overlap. The [coupling instrument](../science/streaming-decoder.md) chooses an outcome whose law is independent of the input and keeps the product overlap for both possible parity classes. The [linear extension](../science/linear-syndromes.md) provides a common instrument before any affine representative is available.

Koashi and Imoto characterize operations that preserve a family of states. In [the memory converse](../science/linear-syndromes.md), exact preservation of binary and triple-prior decision experiments implies a scaled isometry on the pure-state span, which yields the requisite coherent dimension. [Koashi and Imoto, Phys. Rev. A 66, 022318 (2002)](https://doi.org/10.1103/PhysRevA.66.022318)

## Flags for error correction

Flagged weight optimization uses already classical flag values to improve decoder likelihoods. Soft-information repetition-code experiments also use analog measurement records as classical input. These applications motivate asking whether any information is lost when a flag is first converted to a classical value. The present model isolates that readout question with pure state flags and a delayed, otherwise perfect syndrome. [Takada and Fujii, PRX Quantum 5, 030352 (2024)](https://doi.org/10.1103/PRXQuantum.5.030352) · [Hanisch, Hetényi and Wootton, APS Open Sci. 1, 000019 (2026)](https://doi.org/10.1103/y9fh-4x6n)

Savadatti and coauthors certify finite minimum-error advantages from retaining coherence between QEC readout rounds for a specified ensemble of pulses. Their strict receiver counts the entire persistent register and compares the recovery-decision risk with separate adaptive readout. [Savadatti et al., arXiv:2611.25216 (2026)](https://arxiv.org/abs/2611.25216)

## Mixed flags before the syndrome

Ballester, Wehner and Winter give the largest-simple-block rule for exact recovery of late-labelled orthogonal classes in Sec. V. For an invertible weighted Holevo–Helstrom difference, its positive and negative spectral subspaces supply those classes. Bluhm, Rauber and Wolf give a measurement-algebra compression criterion and a qualitative stability threshold for preservation of observable statistics on all input states, with arbitrary classical storage. [Ballester, Wehner and Winter, Sec. V and Eq. (15)](https://arxiv.org/abs/quant-ph/0608014) · [Bluhm, Rauber and Wolf, Ann. Henri Poincaré 19, 1891–1937 (2018), Thms. 5.1 and 6.1](https://arxiv.org/abs/1708.04898v4)

Brandsen, Mandal and Pfister give a three-flag mixed-state example where a paired belief-propagation measurement loses against the full Helstrom measurement. Their Lemma 13 concerns a prescribed tree measurement. In the [mixed-flag result](../science/mixed-flags.md), the receiver may use any joint early instrument and obtains the exact repetition syndrome only after the memory cut. For a fixed prior and independent phase mixing, the result shows a discontinuous exact memory cost and an explicit linear-in-noise risk gap for smaller memory. [Brandsen, Mandal and Pfister, Sec. V and Lemma 13](https://arxiv.org/abs/2207.04984)

The [odd-length theorem](../science/odd-block-memory.md) applies this sign-space criterion to a single biased physical prior. It proves that the selected decisions generate the full matrix algebra at all odd lengths for a common set of overlaps. The proof needs this model-specific generation step because a small number of logical labels alone gives no lower bound on the size of that algebra. The [pure linear-syndrome converse](../science/linear-syndromes.md) has a different hypothesis, requiring one instrument to work for every prior. For mixed independent blocks the product of the discrimination duals forces the complete tuple of sharp decisions already at one prior.

## Exact recovery with monitor-designed flags

Section V of Ballester, Wehner and Winter describes rank-bounded early instruments for perfect prediction with later information. Meng and Ramamoorthy characterize one-way zero-error communication through the confusion graph of a function with side information. The [erasure flag memory result](../science/erasure-flag-memory.md) applies the rank and orthogonality conditions to the correction conflicts of a fixed CSS code. It gives an exact persistent-memory law when the monitor already uses the minimum transmitted flag dimension. [Ballester, Wehner and Winter (2008)](https://arxiv.org/abs/quant-ph/0608014) · [Meng and Ramamoorthy, IEEE Trans. Inf. Theory (2025)](https://doi.org/10.1109/TIT.2025.3594298)

The [bibliography](references.bib) also lists the textbook supporting the [learning route](../learning/WATROUS_BRIDGE.md).


For the [five-qubit timing example](../science/five-qubit-flag-memory.md), the [decagon theorem](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/science/decagon_optimum.md) in Quantum-Singleton-Metadata-Cost gives the global optimum with direct storage. There the monitor chooses a single message for each hidden replacement pair. In the repetition problem the channel supplies a product of site flags, and the decoder chooses what to preserve before the syndrome arrives.
