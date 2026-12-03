# Coherent Records Protect Topological Readout Sign: Constructive Lean 4 Gram-Overlap Sign Protection, Zero-Axiom Type-III Z_2^3 3-Cocycle & Quadratic Ratio Stability

- **Original Paper:** Yi Liang, [arXiv:2612.01317](https://arxiv.org/abs/2612.01317)
- **Date (UTC):** 2026-12-03T02:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5a00f355c6daddd`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_topological_sign_protection.py`](src/verify_topological_sign_protection.py), [`lean/TopologicalSignProtection.lean`](lean/TopologicalSignProtection.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Liang ([arXiv:2612.01317](https://arxiv.org/abs/2612.01317), *Coherent records protect the sign of a topological readout*) shows that a six-region, four-copy coherent-record probe extracts the Type-III SPT cocycle sign without magnitude calibration, protected by positive Gram overlaps and quadratic ratio stability.

## Our Verified Contribution

1. **Gram-Overlap Sign Protection, Zero-Axiom Type-III `ℤ_2^3` 3-Cocycle & Quadratic Ratio Stability (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) multiplying any sign `s ∈ {-1, +1}` by any positive uncalibrated Gram overlap `g > 0` strictly preserves sign and precludes zero; (b) **ZERO-AXIOM `[]`** verification of the Type-III `ℤ_2^3` 3-cocycle identity `δω(a,b,c,d) = 1` across ALL `a,b,c,d ∈ ℤ_2^3` AND nontrivial slant-product Type-III invariant `-1`; and (c) exact cleared-denominator quadratic ratio perturbation bound `D |T - s C| <= 2 C |u - v|` whenever `2 v <= D`.
2. **4,316-Check Type-III 3-Cocycle & Sign-Protection Audit (Python `0/0/0`):** Exhaustively audits all 4,096 quadruples `(a,b,c,d) ∈ (ℤ_2^3)^4`, slant-product invariant `-1`, 100 positive Gram-overlap checks, and 120 quadratic ratio perturbation checks.
