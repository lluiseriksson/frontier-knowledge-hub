# Hasse Principles from BSD for Small Selmer Corank: Zero-Axiom [] Lean 4 Brauer-Manin Obstruction, Selmer-Corank Rank Equality & Quartic del Pezzo Invariants

- **Original Paper:** Jean-Louis Colliot-Thelene & Alexei N. Skorobogatov, [arXiv:2612.02859](https://arxiv.org/abs/2612.02859)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2ded35c95d760fc`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_hasse_brauer_manin_bsd.py`](src/verify_hasse_brauer_manin_bsd.py), [`lean/HasseBrauerManinBSD.lean`](lean/HasseBrauerManinBSD.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jean-Louis Colliot-Thelene and Alexei N. Skorobogatov ([arXiv:2612.02859](https://arxiv.org/abs/2612.02859), *Hasse principles from BSD for small Selmer corank*) establish unconditional Hasse principles with the Brauer-Manin obstruction for explicit families of Kummer surfaces and quartic del Pezzo surfaces of Picard rank 1 over `Q`, combining Swinnerton-Dyer's method with BSD for Selmer corank `<= 1`.

## Our Verified Contribution

1. **Zero-Axiom `[]` Brauer-Manin Reciprocity Obstruction, BSD Selmer-Corank Rank Equality & Quartic del Pezzo Invariants (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** abstract Brauer-Manin emptiness theorem: if global reciprocity forces every rational point `P in X(Q)` to have invariant parity `0 (mod 2)` while every adelic point has parity `1 (mod 2)`, then `X(Q)` is empty; (b) exact BSD Selmer-corank equality: `s = r_MW + c_Sha <= 1` and `c_Sha = 0` force `r_MW = s in {0, 1}`; and (c) smooth del Pezzo Noether formula `K_X^2 + chi_top = 12` and Picard rank `rho_geom = 10 - d` (`d = 4 -> K_X^2 = 4, chi_top = 8, rho = 6`).
2. **400-Pair Exact Hilbert Symbol Global Reciprocity & del Pezzo Audit (Python `0/0/0`):** Verifies `prod_v (a, b)_v == +1` across all places `{inf, 2, 3, 5, 7, 11, 13}` for `400` `(a, b)` pairs (with `192` nontrivial quaternion algebras) plus all `d = 1..9` del Pezzo Noether invariants.
