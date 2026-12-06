# Sweep #13399 — Braunling (arXiv:2504.14153): Higher-Dimensional K-Theoretic Poitou-Tate Duality (`arXiv:2504.14153`, Cycle #1177)

- **Date:** 2026-12-06
- **Paper:** *K-theoretic Poitou--Tate duality in higher dimensions: proper case*, `arXiv:2504.14153` (`math.KT`)
- **Contribution:** [#12511 — `contributions/2026-12-06_braunling_k_theoretic_poitou_tate_proper/NOTE.md`](../contributions/2026-12-06_braunling_k_theoretic_poitou_tate_proper/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13429` | **Lemma ID:** `LEM-2026-12-06-333316536`
- **Verification:** **CLEAN PASS** — verify_braunling_k_theoretic_poitou_tate_proper.py PASS 630/630 + BraunlingKPoitouTateProper.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `deaeecfad38e18c6b2eafe97d67d4d025063e8dcf2254c494263ca6e823a383a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Poitou-Tate duality reflection s + (2d+3-s) = 2d+3 (d=0..6) and Thomason descent homotopy pairing shift (-s-t) + (-s'-t') = -1.
Checked exact Pontryagin annihilator duality |A|*|A^perp| = |B| on Z/p^2 (p=3,5,7), global adelic product formula |x|_inf * prod_p p^{-v_p(x)} = 1, and Dirichlet S-unit ranks.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Poitou-Tate degree reflection/involutivity, Thomason E_2 Anderson shift -1, and valuation inversion.
