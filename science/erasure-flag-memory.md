# Exact erasure flag memory with a delayed syndrome

A monitor that knows the replacement event can choose which quantum flag to send. With the fixed 18-qubit CSS code from [Quantum-Erasure-Flag-Compression](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression), the smallest exact flag has dimension four per block. A receiver can compress that flag before the syndrome and still recover the logical state exactly, including its entanglement with a reference.

## Interface and exact costs

Use $`m`$ independent replacement blocks with the same fixed CSS encoder and positive probability for every event string. The monitor sends a single flag on a noiseless one-way link of the smallest possible dimension, $`4^m`$, without preshared entanglement. The decoder first processes the flag alone. It retains a quantum register and a classical record until it gains access to the corrupted data and can extract the syndrome. It must then implement the identity channel on the encoded logical input.

Every exact flag encoding at this transmission dimension, including mixed flags and flags encoded jointly across blocks, needs at least $`3^m`$ persistent quantum dimensions. That dimension is sufficient. At dimension $`3^m`$ the minimum number of classical outcomes is $`\lceil(4/3)^m\rceil`$. The quantum width is $`\lceil m\log_2 3\rceil`$ qubits. These are worst-case storage costs at the cut. The basis changes, packing and final recovery have their own gate and workspace costs. [Proof and quantum–classical storage tradeoff](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression/blob/99df72e22d13be64c1d2358aca07d4ef742970f6/science/delayed-flag-memory.md)

## Work through the sector measurement

An edge of the conflict graph connects event labels that can demand different logical corrections at the same syndrome. Their flag supports must remain orthogonal within every retained classical outcome. The one-block graph is the 13-vertex Yu–Oh graph with one extra vertex adjacent to every other vertex. Call that vertex the apex. At the minimum transmitted dimension, its flag occupies a line and the other flags lie in the complementary three-dimensional space. Measure which space contains the flag and keep the outcome. The decoder retains a qutrit on the second outcome and can reconstruct the full flag after the syndrome. One retained qubit would have dimension two and cannot support this exact recovery.

For three blocks the transmitted flag has dimension 64, or six qubits. Its sectors are indexed by which blocks have the apex label:

| Number of nonapex blocks | Sectors | Dimension per sector |
| ---: | ---: | ---: |
| 3 | 1 | 27 |
| 2 | 3 | 9 |
| 1 | 3 | 3 |
| 0 | 1 | 1 |

Group the sectors into subspaces of dimensions 27, 27 and 10. The first is the all-nonapex sector, the second contains the three dimension-nine sectors, and the third contains the remaining sectors. Measure only the three-valued group label and pack the indicated subspace into a dimension-27 register. The projection preserves each valid flag within its group. After the syndrome, undo the packing and use the syndrome-conditioned flag measurement to choose the logical correction. This uses five persistent physical qubits and two fixed-length classical bits, where the bits encode three possible outcomes.

To see why the width is sharp, the four mutually conflicting labels in each block define a basis of the optimal transmitted flag space. The edge constraints force each early measurement effect to be scalar within every sector of that basis. At least one branch acts as a nonzero scaled isometry on the entire all-nonapex sector, which has dimension $`3^m`$. In each classical outcome, any active sectors must occupy mutually orthogonal retained subspaces. Grouping sectors accounts for the classical-alphabet bound as well.

## Compare the two decoding interfaces

In the [repetition decoder](streaming-decoder.md), the decoder receives one specified nonorthogonal flag per site and streams those flags into a qubit and a site index. The objective is to attain the full-record minimum logical error. The [linear-syndrome converse](linear-syndromes.md) demands one early instrument that preserves the optimum for every prior. The erasure example uses a monitor-designed message of fixed minimum dimension. Its converse uses zero-error recovery for a full-support replacement model, with orthogonality on every correction conflict.
