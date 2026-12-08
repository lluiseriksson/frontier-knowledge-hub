# Research Pack: arXiv:2612.10881 (`ConfinementQuantumMemoryParity`)

- **Paper:** `arXiv:2612.10881` (`quant-ph`)
- **Title:** Confinement-stabilized heralded quantum memory
- **Authors:** Shreyas Sadugol, Daniel Serrano, Alexander Yosifov, Aditya Iyer
- **Sweep / Cycle:** `SW=19955` / `Cycle #1948` / `OPP-2026-12-08-19985`

## Summary of Exact-Q & Constructive Lean Content
We formalize the exact stabilizer-parity, confinement gap, and logical-error characterization theorems for confinement-stabilized quantum memory (`prop:longrange_necessary`, `lemma:z-action`, `thm:z-preserve`): the $N$-independent short-range sector gap ceiling $\Delta_{b, b'} \le 2 k h$ for $k$-body perturbations $V_\perp$, alternating active-pair Pauli $Z$ eigenvalues ($Z_{p_L} = \hat s_p$, $Z_{p_R} = -\hat s_p$, $Z_{p_L} Z_{p_R} = -1$, $Z_i = +1$ on inactive sites), and the exact GF(2) parity equivalence proving $E_Z = \prod_{i \in \mathcal{B}} Z_i$ preserves $\mathcal{C}$ iff $|\Omega|$ is even and acts as logical $Z$ iff $|\Omega \cap (S \triangle S')|$ is odd in pure-stdlib exact GF(2) Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_confinement_quantum_memory_parity.py` — Pure-stdlib exact GF(2) & spin-chain stabilizer verifier.
- `lean/ConfinementQuantumMemoryParity.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
