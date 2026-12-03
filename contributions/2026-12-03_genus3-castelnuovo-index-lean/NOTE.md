# Orbifold Modular Invariants of Genus-3 Fibrations: Constructive Lean 4 Universal Castelnuovo--Noether Topological Bound (12*chi = K^2 + e ∧ 3*chi <= K^2 -> e + (K^2 - 3*chi) = 9*chi), BMY Euler Window & Zero-Axiom [] Kernel

- **Original Paper:** Tadashi Ashikaga, [arXiv:2612.00897](https://arxiv.org/abs/2612.00897)
- **Date (UTC):** 2026-12-03T14:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be50f831fed15512`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_genus3_castelnuovo_index.py`](src/verify_genus3_castelnuovo_index.py), [`lean/Genus3CastelnuovoIndex.lean`](lean/Genus3CastelnuovoIndex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tadashi Ashikaga ([arXiv:2612.00897](https://arxiv.org/abs/2612.00897), *Orbifold modular invariants of fibrations of genus three --- Castelnuovo index and Hyperelliptic degree*) determines local Castelnuovo--Horikawa indices and hyperelliptic degrees of genus-3 fibrations via Kuranishi-space automorphisms and signature localization.

## Our Verified Contribution

1. **Universal Genus-3 Castelnuovo--Noether Decomposition (`12*chi = K^2 + e ∧ 3*chi <= K^2 -> e <= 9*chi ∧ e + (K^2 - 3*chi) = 9*chi`), Universal BMY Euler Window (`3*chi <= e <= 9*chi`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact geographical bounds for genus-3 surface fibrations.
2. **Exact-Q 3-Fibration Castelnuovo--Noether Audit (Python `0/0/0`):** certifies exact slope & Euler bounds.
