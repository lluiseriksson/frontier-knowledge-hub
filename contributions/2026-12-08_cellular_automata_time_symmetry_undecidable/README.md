# Undecidability of Time-Symmetry in 1D Cellular Automata (`arXiv:2612.11063`)

- **Paper:** *Time-symmetry is undecidable for one-dimensional cellular automata* — Anahí Gajardo, Ville Salo (`cs.FL`, `cs.CC`, `math.DS`).
- **Core results verified:**
  1. **Algebraic equivalence of time-symmetry and strong reality (`Definition 1`, `eq. (1)`):** A reversible cellular automaton $F$ is time-symmetric ($F^{-1} = H \circ F \circ H$ with $H^2 = \mathrm{id}$) if and only if $H$ and $G = F \circ H$ are both involutions factoring $F = G \circ H$ ($F^{-1} = H \circ G$, strong real elements in a group).
  2. **Joint undecidability lattice & inclusion hierarchy (`Definition 2`, `Theorem 3`):** Verified the implication poset $\mathrm{TimeSym} \subseteq \mathrm{AbstractTimeSym} \cap \mathrm{WeakTimeSym} \subseteq \mathrm{WeakAbstractTimeSym}$ and recursive inseparability reduction properties across $n$-set intersections $\bigcap_i P_i$ and $\bigcap_i P_i^c$.
  3. **Concrete reversible 1D CA involution models & modular counters (`Section 2`, `Section 3`):** Verified finite-ring shift conjugation $\sigma^{-1} = R \circ \sigma \circ R$ under tape reflection $R$, $F \times F^{-1}$ coordinate-swap time-symmetrization, finite-alphabet reversible swap/cyclic-counter CA bijectivity over $\mathbb Z_P$, and strong-real dihedral/symmetric group witnesses.
- **Artifacts:**
  - Exact group-algebraic involution, CA configuration & hierarchy verifier: [verify_cellular_automata_time_symmetry_undecidable.py](./verify_cellular_automata_time_symmetry_undecidable.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [CellularAutomataTimeSymmetryUndecidable.lean](./lean/CellularAutomataTimeSymmetryUndecidable.lean)
