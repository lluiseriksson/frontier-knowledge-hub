# Cycle 1416 — Periodicity of Quantum Graph Walks on Regular Graphs

- **arXiv ID**: `2612.06434` (`math.CO`)
- **Authors**: Hiroto Sekido, Etsuo Segawa
- **Title**: *Periodicity of quantum graph walks defined by regular graphs*

## Key Mathematical Structure
1. **Transition Spectrum & Cyclotomic Integral Norm (`thm:mainQ`, `Npro0`)**: For an `l`-regular graph `G` with adjacency spectrum `Spec(M) \subset \mathbb{Q}` and dimensionless `\delta`-coupling `\tau = -l \tan \phi \neq 0` (`\phi = 2\pi m_b / m_a`, `m_a \notin \{1, 2, 4\}`), periodicity of `U_\tau` forces `(-\sigma / l)^{\varphi(m_a)} N(1 + \zeta_{m_a}^{-2m_b}) \in \mathbb{Z}` for all eigenvalues `\sigma`.
2. **Strongly Regular Bipartite Characterization (`mainQ`)**: Among `l`-regular graphs with purely rational eigenvalues, `U_\tau` is periodic if and only if `G` is the `(2l, l, 0, l)`-strongly regular graph, namely `K_{l, l}`.
3. **Phase Spectrum on `K_{l, l}`**: Because `Spec(M(K_{l, l})) = \{l, -l, 0\}` (`Spec(T) = \{1, -1, 0\}`), non-trivial eigenvalues satisfy `\sigma_T = 0` (`\arccos(0) = \pi/2`), closing unitary evolution at period `4`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (cyclotomic rational `Fraction` arithmetic & `K_{l,l}` unitary coin checks, zero float): [verify_regular_quantum_walk_periodicity.py](verify_regular_quantum_walk_periodicity.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [RegularQuantumWalkPeriodicity.lean](lean/RegularQuantumWalkPeriodicity.lean)
