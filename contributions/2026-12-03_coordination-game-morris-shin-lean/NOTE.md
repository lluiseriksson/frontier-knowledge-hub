# Information Acquisition in Coordination Games with Heterogeneous Players: Constructive Lean 4 Universal Morris-Shin Linear Best-Response Decomposition, Heterogeneous Unique Consensus Determinant & Zero-Axiom [] r=3/5 Kernel

- **Original Paper:** Omer Edhan, Alessia Isopi, [arXiv:2612.03633](https://arxiv.org/abs/2612.03633)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`055c246c39d2e280`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_coordination_game_morris_shin.py`](src/verify_coordination_game_morris_shin.py), [`lean/CoordinationGameMorrisShin.lean`](lean/CoordinationGameMorrisShin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Omer Edhan and Alessia Isopi ([arXiv:2612.03633](https://arxiv.org/abs/2612.03633), *Information Acquisition in Coordination Games with Heterogeneous Players*) study information acquisition in beauty-contest coordination games with heterogeneous players and convex attention costs.

## Our Verified Contribution

1. **Universal Morris-Shin Quadratic Loss Completing-the-Square Identity `D*((D-r)(a-theta)^2 + r(a-a_j)^2) = (D*a - ((D-r)*theta + r*a_j))^2 + r(D-r)(theta - a_j)^2` (Exact Linear Best Response), Universal Heterogeneous Contraction Determinant `D^2 - r1*r2 > 0` (Unique Nash Consensus) & Zero-Axiom `[]` `r = 3/5` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively unique linear best responses and equilibrium uniqueness.
2. **Morris-Shin Best-Response Quadratic Gap & Heterogeneous `(r1=2/5, r2=3/4)` Consensus Equilibrium Audit (Python `0/0/0`):** certifies exact rational coordination equilibria.
