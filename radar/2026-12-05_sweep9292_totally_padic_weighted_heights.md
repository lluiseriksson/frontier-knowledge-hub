# Sweep #9292 — Weighted Multi-Polynomial Height Bounds & Isolation of i_2 = (1/2) log 2 (`arXiv:2611.40795`, Cycle #639)

- **Date:** 2026-12-05
- **Paper:** *Weighted error terms in lower bounds for totally p-adic integers (arXiv:2611.40795)*, `arXiv:2611.40795` (`Number Theory / Diophantine Geometry & Heights`)
- **Contribution:** [#8958 — `contributions/2026-12-05_totally_padic_weighted_heights/NOTE.md`](../contributions/2026-12-05_totally_padic_weighted_heights/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9322` | **Lemma ID:** `LEM-2026-12-05-333315998`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_totally_padic_weighted_heights.py) passed 183 exact 2-adic/5-adic valuation infimum, simplex weight, and log 5 separation checks (`CERT_SHA256=2abe13b3e8303dc8e101d3bad694334f6e1fb1af8304316e29521d6e20d655a3`); Lean 4.36.0 (`TotallyPadicWeightedHeights.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `2abe13b3e8303dc8e101d3bad694334f6e1fb1af8304316e29521d6e20d655a3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked all residue classes in Z/64Z under f_1=x, f_2=x^2-1, f_3=x^4+3x^2+4 with t=(11/30,3/10,1/3), confirming m_2 = 47/60 and isolated height gap 47/60 - 1/4 = 8/15 > 1/2.
Checked 5-adic unit congruences mod 125 giving v_5(f_2) >= 6, m_5 >= 39/140, and rigorous rational log 5 series proof that u_5 > (1/6) log 5 >= n_5 (183 checks total).
Lean 4 TotallyPadicWeightedHeights.lean verified 20 theorems cleanly (0 bad axioms, CERT_SHA256 2abe13b3e8303dc8e101d3bad694334f6e1fb1af8304316e29521d6e20d655a3).
