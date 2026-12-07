# Sweep #14804 — Misawa-Sawa-Spiranec (arXiv:2611.25516): Rational Designs & Prouhet-Tarry-Escott Problems (`arXiv:2611.25516`, Cycle #1247)

- **Date:** 2026-12-07
- **Paper:** *Rational Designs and Prouhet-Tarry-Escott Problems*, `arXiv:2611.25516` (`math.CO`)
- **Contribution:** [#13841 — `contributions/2026-12-07_misawa_sawa_spiranec_rational_designs_pte/NOTE.md`](../contributions/2026-12-07_misawa_sawa_spiranec_rational_designs_pte/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14834` | **Lemma ID:** `LEM-2026-12-07-333316606`
- **Verification:** **CLEAN PASS** — verify_misawa_sawa_spiranec_rational_designs_pte.py PASS 140/140 + MisawaSawaSpiranecRationalDesigns.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `f442f5d84f42c70f7582668ec05c4fe5d7e1ce6660a3e279ffd7d2bb4cc3849d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified binary (t=1..5) and ternary (t=2) Prouhet power-sum partitions and exact D_4/O_h rational spherical cubature matching all degree <=5 monomial integrals over Q without floats.
Verified exact circle cardinality spectra 2304 = 2^8*3^2 | 4608 | 9216 and explicit inverse formulas for both rho and rho+1 across Thuswaldner-Ziegler cubic rings for -10 <= a <= 10.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for circle spectrum divisibility, rational stereographic identity (u^2-v^2)^2+(2uv)^2=(u^2+v^2)^2, Prouhet deg 1..3 moments, S^2 5-design balance, and Thuswaldner-Ziegler unit inverses.
