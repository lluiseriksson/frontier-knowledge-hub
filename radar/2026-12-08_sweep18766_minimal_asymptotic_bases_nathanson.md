# Sweep #18766 — Negative Resolution of Nathanson's 1989 Problem 9 for All Orders h >= 3 (`arXiv:2612.10868`, Cycle #1649)

- **Date:** 2026-12-08
- **Paper:** *On some properties of minimal asymptotic bases of order h*, `arXiv:2612.10868` (`Additive Number Theory, Sumsets & Asymptotic Density Discrepancy (math.NT, math.CO)`)
- **Contribution:** [#17499 — `contributions/2026-12-08_minimal_asymptotic_bases_nathanson/NOTE.md`](../contributions/2026-12-08_minimal_asymptotic_bases_nathanson/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18796` | **Lemma ID:** `LEM-2026-12-08-333317008`
- **Verification:** **CLEAN PASS** — python -W error verify_minimal_asymptotic_bases_nathanson.py -> CHECKS=85/85, OVERALL: ALL PASS; lean -DwarningAsError=true MinimalAsymptoticBasesNathanson.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `840b61346d628654cbc6a699d8a1457e261464a45d9a9809e3d15792fecefc42`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructive proof of Remark discrepancy contradiction bound 2*h + 2 < 3*h (forcing |A(x) - x/h| <= 2 + 2/h = O(1) whenever bounded along even integers for h >= 3), settling Nathanson's Problem 9
Exact Lemma 1 set-surgery verification of W = (U \ D) U V interval counting & doubling discrepancy transfer across [a, b] intervals and [0, x] prefixes
Exhaustive finite sumset minimality verification demonstrating essential-element loss and sharp h=2 (Janczak-Schoen O(1) possible) vs h >= 3 (unbounded error required) dichotomy
