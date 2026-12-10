# Sweep #25232 — The McGee graph is the unique regular graph of girth seven and excess two (`arXiv:2612.09916`, Cycle #2776)

- **Date:** 2026-12-09
- **Paper:** *The McGee graph is the unique regular graph of girth seven and excess two*, `arXiv:2612.09916` (`Algebraic Graph Theory & Combinatorics, McGee Graph & Moore Bounds (math.CO)`)
- **Contribution:** [#22796 — `contributions/2026-12-09_mcgee_graph_girth_seven_excess_two/NOTE.md`](../contributions/2026-12-09_mcgee_graph_girth_seven_excess_two/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25137` | **Verifier SHA-256:** `a47e2e552d58b0988ca05efe558fe88b0dcf3b3713c4dcfa3d954dc51bf2cd59`
- **Verification:** **CLEAN PASS** — `python -W error verify_mcgee_girth_seven.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true McGeeGirthSevenExcess.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial suites on the 24-vertex McGee LCF graph (girth 7, M_3=22, Q_3(A)=J-E commuting 2-factor matching) and 14 odd-degree handshake bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mooreGirth7_poly_form, odd_deg_excess3_odd, and odd_deg_excess4_even (ALL_ZERO_BAD)
