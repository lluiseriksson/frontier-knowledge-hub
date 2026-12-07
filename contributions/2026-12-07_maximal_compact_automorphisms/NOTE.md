# Cycle 1412 — Maximal Compact Subgroups of Automorphism Groups

- **arXiv ID**: `2612.07181` (`math.GR`)
- **Authors**: Colin Jahel, Matthieu Joseph, Emmanuel Roy
- **Title**: *Some maximal compact subgroups of Aut(X,mu) and Aut(X,[mu])*

## Key Mathematical Structure
1. **Transfer Across Homomorphic Polish Topologies (`thm.examplescompactmax`, `thm.changingcompactmax`, `thm.compactmaxHomeo`)**: For a compact homogeneous `K`-space `X` with Haar probability measure `\mu`, maximality of `K` as a compact subgroup is equivalent across `\mathrm{Homeo}(X)`, `\mathrm{Homeo}(X, \mu)`, `\mathrm{Aut}(X, \mu)`, and `\mathrm{Aut}(X, [\mu])`.
2. **Index-2 Orthogonal Rigidity (`fact.homomOrthogonal`)**: Every injective continuous endomorphism `\varphi: \mathcal{O}_n \to \mathcal{O}_n` is surjective because `\mathcal{SO}_n` is the connected identity component of index `[\mathcal{O}_n : \mathcal{SO}_n] = 2`, forbidding `\varphi(\mathcal{O}_n) = \mathcal{SO}_n`.
3. **Obstructions for Non-Maximal & Polish Groups (`prop.leftaction`, `prop.HomeoCantor`)**: Left multiplication of an infinite compact `K` is never maximal compact in `\mathrm{Aut}(K, m)` (via `K \times K`, inversion, or `\mathrm{Sym}(\{0,1,2\}) \times (\mathbb{Z}/2\mathbb{Z})^{\ge 3}`), and Cantor-space ultrametric truncation `\tilde d = \min(\varepsilon, d)` preserves `\mathrm{Isom}(X, d)` while strictly enlarging it with local swaps.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, pure stdlib, zero float): [verify_maximal_compact_automorphisms.py](verify_maximal_compact_automorphisms.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [MaximalCompactAutomorphisms.lean](lean/MaximalCompactAutomorphisms.lean)
