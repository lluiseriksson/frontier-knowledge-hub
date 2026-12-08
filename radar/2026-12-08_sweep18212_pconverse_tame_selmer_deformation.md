# Sweep #18212 — Odd-p Gross-Zagier Converse via Tame Selmer Deformation (`arXiv:2612.09147`, Cycle #1540)

- **Date:** 2026-12-08
- **Paper:** *Notes on the p-converse to the Gross--Zagier and Kolyvagin theorem for odd p, as announced by OpenAI*, `arXiv:2612.09147` (`Number Theory / Elliptic Curves, Selmer Groups & Iwasawa Theory (math.NT)`)
- **Contribution:** [#17040 — `contributions/2026-12-08_pconverse_tame_selmer_deformation/NOTE.md`](../contributions/2026-12-08_pconverse_tame_selmer_deformation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18242` | **Lemma ID:** `LEM-2026-12-08-333316899`
- **Verification:** **CLEAN PASS** — python -W error verify_pconverse_tame_selmer_deformation.py -> CHECKS=402/402, OVERALL: ALL PASS; lean -DwarningAsError=true PconverseTameSelmerDeformation.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `c1f64ad94753701ccab75f73e8fab81b6d3fa39e0e437b6a7391bc15c4684e50`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact p-adic valuation verification v_p(C(p^n, k)) = n - v_p(k) >= n - c_b grounding tame ring-class character deformation (1+t)^{p^n} == 1 mod (p^{n-c_b}, t^b)
Exact Poitou-Tate skew-symmetric obstruction pairing [[0, kappa], [-kappa, 0]] with det = kappa^2 > 0 showing dim S_b^+/- = 2 for all b >= 1
Exact conjugation-inversion parity kill (1+t)^{-1} - 1 = -t + O(t^2) + loc_v = 0 raising vanishing order to b_* = 3 > 2 and prime-to-p primitive theta^{-1} f^[p]
