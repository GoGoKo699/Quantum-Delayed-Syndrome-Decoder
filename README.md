# Quantum Delayed Syndrome Decoder

**How many qubits of error information should a decoder keep while it waits for the syndrome?** One qubit suffices for pure, nonorthogonal repetition-code flags. A streaming instrument fuses the flags as they arrive. After the syndrome, the retained qubit and a classical index give the same minimum logical error as a collective measurement that waits with all the flags.

In a four-site example with independent bit flips of probability $`1/4`$ and flag overlap $`0.99`$, any joint measurement that keeps only classical information before the syndrome has logical error more than $`2.5\times10^{-6}`$ above the delayed optimum. The ideal full-record and streaming error is approximately $`0.1225991921`$. The certified streaming advantage survives an independent final phase flip of probability up to $`1.9\times10^{-5}`$.

| Question | Result |
| --- | --- |
| What suffices for any repetition block with pure flags? | One persistent qubit, a classical index and one fusion per flag after the first |
| Can a purely classical record match it? | It cannot attain the ideal optimum in the biased four-flag example. At equal priors a collective early measurement can attain the optimum. |
| What changes for pure flags with a binary linear syndrome $`Hx=s`$? | $`k=\dim\ker H`$ coherent qubits preserve every conditional decision. They are necessary for a fixed early instrument that must work for all priors on a syndrome class with a nonconstant decision label. |

## Phase noise on the incoming flags

**A decision between two corrections can require every flag qubit.** For example, fix the physical flip probability at $`2/5`$ and the pure flag overlap at $`1/e`$. Let each incoming flag independently suffer a phase flip with any fixed rational probability $`0\lt\eta\lt8/35`$. For every odd block length $`n\ge3`$, matching the all-flags optimum takes exactly $`n`$ retained qubits. This covers arbitrary joint early processing and unlimited classical storage. With no phase noise one qubit suffices, and even with this noise one qubit stays within $`\eta`$ of the optimum in absolute logical error.

The [odd-block memory law](science/odd-block-memory.md) gives the wider parameter range, the exceptional-set qualification and the extension to independent blocks scored on the complete correction tuple. The exact memory cost alone gives no length-independent penalty at a fixed error tolerance.

At the separate [three-site test point](science/mixed-flags.md) with overlap $`3/5`$, physical flip probability $`2/5`$ and incoming phase-flip probability $`1/8`$, every decoder retaining at most two qubits loses more than 0.000013 in absolute logical-error probability.

## Sister result on exact erasure recovery

In [Quantum-Erasure-Flag-Compression](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression), a monitor designs the flag message and the decoder must recover an unknown logical state exactly. For three blocks of the fixed CSS code, the monitor sends six qubits. The decoder keeps five qubits and a three-symbol classical record while it waits for the syndrome. The [sister result](science/erasure-flag-memory.md) gives the exact storage costs for any number of blocks.

## Sister result on one-qubit metadata at the Singleton boundary

For the fixed five-qubit $`[[5,1,3]]`$ code, uniformly replace one of its ten pairs by maximally mixed qubits. A monitor knowing only the pair sends one unassisted qubit before the data or syndrome arrive. Immediate measurement with unlimited classical storage gives optimal all-trial entanglement fidelity $`41/80`$. Keeping the noiseless qubit gives $`(47+9\sqrt5)/128`$, the **exact optimum over all ten flag states and arbitrary joint recovery**. The [decagon theorem](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/science/decagon_optimum.md) proves this by optimizing the measurement and encoding together. See [the five-qubit timing comparison](science/five-qubit-flag-memory.md) for the distinct roles of [Quantum-Singleton-Metadata-Cost](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost) and [Quantum-Erasure-Flag-Compression](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression).

## Run the streaming decoder

1. **Keep one flag.** Use the first supplied flag as the accumulator and record its site. For each new flag, initialize one auxiliary qubit to zero and apply the [calibrated three-qubit fusion](science/streaming-decoder.md#resources-and-implementation). Measure both meter qubits in the computational basis and release them. If their two-bit record selects the incoming flag's sign, update the retained site index. Every outcome supplies a valid accumulator.
2. **Use the syndrome.** When the adjacent-check syndrome arrives, compute its two candidate error patterns and their conditional probabilities. Use the retained site to match the accumulator's two candidate states to those patterns. Rotate to the known [binary decision basis](learning/WATROUS_BRIDGE.md#translate-the-notation), measure the accumulator and return the selected Pauli correction for the recovery endpoint to apply to the code block.

One supplied flag is consumed per site. The persistent record is one qubit and a classical site index. The circuit also requires auxiliary preparation and release, two meter bits per fusion, calibrated overlaps and controls, and the final basis rotation. The [full-record benchmark](science/model.md#full-record-optimum) gives the ideal logical error. The [noise analysis](science/noise.md) accounts for specified deviations.

## Read the science

- [Model and exact recovery objective](science/model.md) defines the flag channel, the syndrome cut and the full-record benchmark.
- [Streaming decoder](science/streaming-decoder.md) gives the two-flag fusion instrument and its physical workspace.
- [Early readout](science/early-readout.md) proves the finite joint-measurement gap and the exponent for adaptive single-flag measurements.
- [Noise](science/noise.md) gives finite and asymptotic results for phase flips in the accumulator and a separate bound on arbitrary gate deviations.
- [Mixed incoming flags](science/mixed-flags.md) gives quantitative risk bounds for three sites.
- [Odd-block memory](science/odd-block-memory.md) proves why each incoming qubit can be necessary even for a fixed prior and a binary decision.
- [Linear syndromes](science/linear-syndromes.md) extends the construction and proves the memory lower bound for all-prior sufficiency.

The pure- and mixed-flag results use calibrated flag states, a classical distribution of Pauli bit flips and an exact, delayed syndrome. The full zero-memory collective error exponent and the minimum memory at a single fixed prior for general linear syndromes with several logical labels remain open. The [related work](references/RELATED_WORK.md) explains the connections to state discrimination, quantum belief propagation and decoder flags.

## Learn the project

John Watrous’s *The Theory of Quantum Information* (2018) is the educational anchor. The [Watrous bridge](learning/WATROUS_BRIDGE.md) links the textbook measurements and channels to the decoder. The [30 milestones](learning/MILESTONES.md) lead from the two-state test through the noise comparisons and the linear-syndrome construction. The [LLM guide](llms.txt) points to exact scientific and educational routes.

## Reproduce the finite checks

From the repository root, run:

```bash
python3 verification/run_all.py
```

The checks use only the Python standard library. They verify the fusion probabilities and overlaps, reproduce the four-flag witness and certify the storage-noise tolerance, the mixed-flag memory gap and its limit at weak input dephasing. For odd lengths 3 through 9 they also check the separation of basis words and both orders of the commutator argument. The [verification guide](verification/README.md) gives the expected results and their scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
