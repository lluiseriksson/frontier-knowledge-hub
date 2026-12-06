# Sweep #13863 — Pascaleff-Pavia-Sibilla (arXiv:2504.16935): Higher E_n-Koszul Duality & n-Affineness of Betti Stacks (`arXiv:2504.16935`, Cycle #1196)

- **Date:** 2026-12-06
- **Paper:** *Higher Koszul duality and n-affineness*, `arXiv:2504.16935` (`math.AT`)
- **Contribution:** [#12950 — `contributions/2026-12-06_pascaleff_pavia_sibilla_higher_koszul_naffine/NOTE.md`](../contributions/2026-12-06_pascaleff_pavia_sibilla_higher_koszul_naffine/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13893` | **Lemma ID:** `LEM-2026-12-06-333316555`
- **Verification:** **CLEAN PASS** — verify_pascaleff_pavia_sibilla_higher_koszul_naffine.py PASS 186/186 + PascaleffPaviaSibillaKoszulN.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `1d9be1cb97bc9754264a9c515422282a741ef42d566c0fe20883806e943954ed`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Theorem D n-affineness parity across 1 <= n, k <= 9 and free rational Eilenberg-MacLane cohomology profiles separating even polynomial Sym from odd Euler-zero exterior Lambda.
Checked Theorem B truncation thresholds showing (n+1)-loop shift pi_r(Omega_*^{n+1} X) = pi_{r+n+1}(X) clears lower homotopy below n+1.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving even vs odd B^m G_a affineness parity flips, loop composition shifts, and odd exterior Euler vanishing.
