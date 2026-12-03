# Entanglement-Enhanced Multimode Boson Bunching: Constructive Lean 4 2x2 Permanent-Determinant Complementarity, Zero-Axiom [] Z[i] 4-Mode DFT Suppression/24x-Bunching Kernel & n! Enhancement

- **Original Paper:** Leo Pioge, Nicolas J. Cerf & Leonardo Novo, [arXiv:2612.04308](https://arxiv.org/abs/2612.04308)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a25ed49fff402e8b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_multimode_boson_bunching.py`](src/verify_multimode_boson_bunching.py), [`lean/MultimodeBosonBunching.lean`](lean/MultimodeBosonBunching.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leo Pioge, Nicolas J. Cerf, and Leonardo Novo ([arXiv:2612.04308](https://arxiv.org/abs/2612.04308), *Entanglement-enhanced multimode boson bunching*) study multiphoton interference and entanglement-driven boson bunching across multimode linear-optical interferometers.

## Our Verified Contribution

1. **Universal 2x2 Permanent-Determinant Complementarity, Zero-Axiom `[]` `Z[i]` 4-Mode DFT Suppression/Bunching Kernel & Universal `n!`-Enhancement (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal 2x2 bosonic-vs-singlet identity `perm(M)^2 + det(M)^2 = 2*((ad)^2 + (bc)^2)` (specializing at balanced `H_2` to `perm = 0` 100% bunching vs `det = -2` 100% singlet anti-bunching); (b) **ZERO-AXIOM `[]`** exact Gaussian-integer `Z[i]` kernel verification of 4-mode DFT `F_4` unitarity (`F_4 F_4^* = 4*I_4`), forbidden-pattern permanent suppression (`perm(F_4) = 0`, `perm(0,0,1,2) = 0`), allowed pattern `perm(0,0,2,2) = -8`, and full 4-photon bunching `perm(0,0,0,0) = 24 = 4!`; and (c) universal factorial bunching enhancement floor `fact(n) >= n` (`n >= 1`) and `fact(n) >= 2` (`n >= 2`).
2. **Exact `Q[i]` Permanent & Unitarity Multimode Bunching Audit (Python `0/0/0`):** Verifies HOM `P(1,1)=0`, singlet `P(1,1)=1`, `U_4` unitarity, `P(4,0,0,0) = 3/32` (`24x` over distinguishable), `P(2,0,2,0) = 1/16`, and `n!` enhancements (`n = 2..6`).
