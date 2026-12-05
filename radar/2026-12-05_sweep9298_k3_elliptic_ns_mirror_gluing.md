# Sweep #9298 — Monodromy Neron-Severi Certification, Tardigrade K3 & 18 Tyurin Mirror Splittings (`arXiv:2611.41585`, Cycle #645)

- **Date:** 2026-12-05
- **Paper:** *Computational Tools for Families of Elliptic Surfaces: Neron-Severi and Mirror Symmetry*, `arXiv:2611.41585` (`Algebraic Geometry / Elliptic K3 Surfaces & Mirror Symmetry`)
- **Contribution:** [#8964 — `contributions/2026-12-05_k3_elliptic_ns_mirror_gluing/NOTE.md`](../contributions/2026-12-05_k3_elliptic_ns_mirror_gluing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9328` | **Lemma ID:** `LEM-2026-12-05-333316004`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_k3_elliptic_ns_mirror_gluing.py`, `-W error`, 1,335 exact checks, sha256 `fdc826ebd6bacdba9afd02c7c3c231180a1ef645608702a26c252458d7bf6065`) + Lean 4.36.0 (`K3EllipticNsMirrorGluing.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `fdc826ebd6bacdba9afd02c7c3c231180a1ef645608702a26c252458d7bf6065`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Monodromy pigeonhole bound (`prop:monodromy`): whenever `rho_min + rho_max < rank(H_2) + rank(Trv)` and `Trv^perp \otimes Q` hosts an irreducible monodromy subrepresentation `V` of dimension `rank(H_2) - rho_min`, `V` cannot fit inside `(Trv^perp \cap NS) \otimes Q`, forcing `rank(NS) = rho_min` cleanly.
Tardigrade Feynman integral certification (`sec:tardigrade`): conic-splitting intersections establish `rho >= 11` (`MW` rank `2`); a second `2 I_4 + I_2` fibration has `rank(Trv) = 9` (`2 + 3 + 3 + 1`), `rank(Trv^perp) = 13`, and an irreducible `11`-dimensional monodromy summand, certifying `rank(NS) = 11` cleanly (`11 + 11 = 22 < 31`).
18 Tyurin K3 mirror splittings (`def:allowable`, `thm:mirror`): every allowable degeneration into rational elliptic surfaces `Y_1, Y_2` satisfies `e(Y_1) + e(Y_2) = 24` and monodromy shear `e(Y_1) - 12 = -K_{V_1}^2` across `D_16`, `E_8 E_8`, `A_17`, `D_16 A_1`, and `E_7 D_10` Weierstrass families.
Coupling group non-invariance (`cor:coupling1`-`cor:coupling3`): birational Tyurin models sharing `(L, I)` can switch `Q(L) = 0` vs `Z`, yield `MW` rank `1` with `Q(Gamma) = 0`, or produce distinct finite torsion `Q(L) = Z/4Z` vs `Q(Gamma) = Z/2Z`.
