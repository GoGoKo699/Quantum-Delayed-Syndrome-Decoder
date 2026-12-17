# One retained qubit for hidden two-site replacement

For the fixed five-qubit $`[[5,1,3]]`$ code, uniformly replace one of its ten pairs by maximally mixed qubits. A monitor knowing only the pair sends one unassisted qubit before any data or syndrome arrive. Measuring this qubit early, even with unlimited classical storage and optimized flag states, gives optimal all-trial entanglement fidelity $`41/80`$. Retaining it allows $`(47+9\sqrt5)/128`$ (approximately 0.524411), the exact optimum with binary final flag decisions and also the unrestricted recovery optimum for the specified ten equatorial flags. The effective flag POVM then has one nonzero correction effect for the zero syndrome and two for each of the other fifteen. The global optimum allowing arbitrary flag states and joint recovery obeys $`(47+9\sqrt5)/128\le F_e^*\le0.52795`$; see the central proof for the exact converse. Joint numerical searches do not certify equality.

## What changes in the timing problem

In the original [repetition-code model](model.md), the decoder receives supplied nonorthogonal site flags; the syndrome selects between two complementary error strings. Here the monitor designs one qubit conditioned only on a pair label. The physical replacement is a uniform mixture of sixteen supported Pauli errors, not a known Pauli string reported by the monitor. The data and syndrome arrive after the flag, and no additional coherent memory, entanglement-assisted link or postselection is available.

The [early-readout interface](early-readout.md) still permits a general POVM with unlimited classical output before the syndrome; its decision can depend on that output and the later syndrome. The late decoder sees four candidate logical Pauli correction classes at each nonzero syndrome, rather than two complementary strings. It may in principle use a multi-outcome POVM. For the specified equatorial flags, the four aggregate payoff operators commute, and their strict eigenvalue comparisons select only two correction effects. This is not a general claim that every qubit discrimination problem is binary.

The earlier [exact erasure flag memory result](erasure-flag-memory.md) involves the 18-qubit CSS encoder and different storage and transmission costs; it remains intact. Together these results distinguish exact storage costs, preserving a supplied ensemble's discrimination risk, and designing a quantum flag to maximize a finite all-trial score.

## Sister contributions and verification

- [Quantum-Erasure-Flag-Compression](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression) supplies the unmarked physical replacement model and the grouping of errors into logical corrections rather than individual Pauli strings.
- [Quantum-Singleton-Metadata-Cost](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost) supplies the Singleton-saturating data code, all-trial entanglement fidelity, and central proof of the new fixed-code connection.

The shared proof is maintained in [Quantum-Singleton-Metadata-Cost](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost). It enumerates the 160 equally weighted location–Pauli trials, establishes the exact early and binary optima, reduces arbitrary late recovery to conditional flag discrimination, and records the remaining global optimization gap. See the [shared proof and verification route](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/main/science/five_qubit_flag_memory.md).
