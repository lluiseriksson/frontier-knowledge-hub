# Sweep #5192 — Boundary vs Coboundary Reduction Geometry (`arXiv:2612.05618`, Cycle #381)

- **Date:** 2026-12-04
- **Paper:** *Boundary versus Coboundary Reduction: Geometry and Complexity*, `arXiv:2612.05618` (`cs.CG / math.AT`)
- **Contribution:** [#5046 — `contributions/2026-12-04_boundary_vs_coboundary/NOTE.md`](../contributions/2026-12-04_boundary_vs_coboundary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5217` | **Lemma ID:** `LEM-2026-12-04-333315741`
- **Verification:** **CLEAN PASS** — Pure-int/Fraction Rips & Cech exact F_2 reductions, barcode duality, line binom(m,3), polygon (m^2-9)/8, & Gram PD all pass (SHA-256 `b2ebbe94f114ed6098bf645ad153b70f58a5d5184e87ff07867aaa8ef066ca66`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Executed full F_2 standard boundary reduction and coboundary reduction (with Kruskal clearing & apparent pairs) across exact int/Fraction Rips & Cech filtrations, verifying identical barcodes and Rips S = C = E(RNG)\E(MST) vs Cech S subsetneq C <= E(Gab)\E(MST) on an explicit exceptional-edge witness.
- Verified perturbed 3x3 grid yields (3-1)^2 = 4 positive-length Rips bars and planar sparsity bounds (m-3, 2m-5).
- Verified tight Theta(m) line cost separation (zero surviving columns, exact binom(m,3) cofacet exams vs boundary potential unwinding) and perturbed odd m-gon (m=9,11,13) exact refinement-invariant Cech coboundary additions (m^2-9)/8 in {9,14,20}.
- Verified Sylvester positive-definiteness of rational Gram matrices realizing arbitrary K_m strict edge orders (Proposition A.1), plus a 20-theorem constructive Lean 4.36.0 proof (0 Classical.choice).
