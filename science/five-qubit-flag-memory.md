# One retained qubit for hidden two-site replacement

For the fixed five-qubit $`[[5,1,3]]`$ code, uniformly replace one of its ten pairs by maximally mixed qubits. A monitor knowing only the pair sends one unassisted qubit before the data or syndrome arrive. Immediate measurement with unlimited classical storage gives optimal all-trial entanglement fidelity $`41/80`$. Keeping the noiseless qubit gives $`(47+9\sqrt5)/128`$, the **exact optimum over all ten flag states and arbitrary joint recovery**. The [decagon theorem](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/science/decagon_optimum.md) proves this by optimizing the measurement and encoding together. The regular decagon uses one correction at zero syndrome and two at each of the other fifteen syndromes.

## What changes in the timing problem

In the original [repetition-code model](model.md), the decoder receives supplied nonorthogonal site flags. The syndrome selects between two complementary error strings. Here the monitor designs one qubit conditioned only on a pair label. The physical replacement is a uniform mixture of sixteen supported Pauli errors. The monitor lacks the Pauli label. The data and syndrome arrive after the flag, and no additional coherent memory, entanglement-assisted link or postselection is available.

The [early-readout interface](early-readout.md) still permits a general POVM with unlimited classical output before the syndrome. Its decision can depend on that output and the later syndrome. The late decoder sees four candidate logical Pauli correction classes at each nonzero syndrome, rather than two complementary strings. It may in principle use a multi-outcome POVM. For the specified equatorial flags, the four aggregate payoff operators commute, and their strict eigenvalue comparisons select only two correction effects. Other flag ensembles can need more than two outcomes.

The earlier [exact erasure flag memory result](erasure-flag-memory.md) involves the 18-qubit CSS encoder and different storage and transmission costs. Together these results distinguish exact storage costs, preserving a supplied ensemble's discrimination risk, and designing a quantum flag to maximize a finite all-trial score.

## Sister contributions and verification

- [Quantum-Erasure-Flag-Compression](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression) supplies the unmarked physical replacement model and the grouping of errors into logical corrections rather than individual Pauli strings.
- [Quantum-Singleton-Metadata-Cost](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost) supplies the Singleton-saturating data code, all-trial entanglement fidelity, and central proof of the new fixed-code connection.

The [central reduction](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/science/five_qubit_flag_memory.md) enumerates all 160 equally weighted location–Pauli trials, establishes the early score and reduces late recovery to conditional flag discrimination. The [global certificate](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/293d65ead4b008cd0e4095d8fcb8ce84060b75e5/science/decagon_optimum.md) covers arbitrary measurements in direct storage. It also gives the threshold for unreported isotropic noise when only the qubit crosses the delay. A receiver that keeps a partial measurement record alongside the noisy qubit has a different resource budget.
