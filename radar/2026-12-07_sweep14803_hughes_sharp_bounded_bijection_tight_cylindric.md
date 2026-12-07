# Sweep #14803 — Hughes (arXiv:2611.25684): Sharp Bounded Bijection for Tight Cylindric Partitions (`arXiv:2611.25684`, Cycle #1246)

- **Date:** 2026-12-07
- **Paper:** *A sharp bounded bijection for tight cylindric partitions*, `arXiv:2611.25684` (`math.CO`)
- **Contribution:** [#13840 — `contributions/2026-12-07_hughes_sharp_bounded_bijection_tight_cylindric/NOTE.md`](../contributions/2026-12-07_hughes_sharp_bounded_bijection_tight_cylindric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14833` | **Lemma ID:** `LEM-2026-12-07-333316605`
- **Verification:** **CLEAN PASS** — verify_hughes_sharp_bounded_bijection_tight_cylindric.py PASS 163/163 + HughesSharpCylindricBijection.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `f73b961e48fd1edb2d07acf7c59558c7e43a6403638cb05270a5cc424617c7eb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustively verified exact equality of ordinary-sector tight cylinder counts and multiplicity-<r partition counts across six canonical profiles for all deficits 0 <= d <= min(r,l)*n.
Confirmed exact missed-partition drop of 1 (or 2 when n=1, l=r+1, c_{r-1}=1) at d=min(r,l)*n+1 and Theorem 1(ii) exact first signed deficit n*kappa (and empty signed sector for (l,0,...,0)).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for score balances, missed partition weight equalities at mn+1, signed difference vector sums (r-j)s_j + j(s_j-l) = delta_j, and Bezout threshold d=n.
