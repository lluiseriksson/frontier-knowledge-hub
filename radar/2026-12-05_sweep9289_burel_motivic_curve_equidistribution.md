# Sweep #9289 — Motivic Equidistribution of Curves in Low-Degree Hypersurfaces (`arXiv:2611.17120`, Cycle #636)

- **Date:** 2026-12-05
- **Paper:** *Equidistribution of curves in hypersurfaces of low degree (arXiv:2611.17120)*, `arXiv:2611.17120` (`Algebraic Geometry / Motivic Circle Method`)
- **Contribution:** [#8955 — `contributions/2026-12-05_burel_motivic_curve_equidistribution/NOTE.md`](../contributions/2026-12-05_burel_motivic_curve_equidistribution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9319` | **Lemma ID:** `LEM-2026-12-05-333315995`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_burel_motivic_curve_equidistribution.py) passed 426 exact threshold-dimension, expected-dimension xi_e normalization, degree cutoff, and Hodge-Deligne polynomial checks (`CERT_SHA256=83b8027322e1416202d209d422b32be11781e1ac49f4bb3424cfedb42acfd556`); Lean 4.36.0 (`BurelMotivicCurveEquidistribution.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `83b8027322e1416202d209d422b32be11781e1ac49f4bb3424cfedb42acfd556`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked exponential threshold dimensions d=2..8, symbolic normalization xi_e - 1 + l + g + dim W == (n-d+1)e - (n-1)(g-1) - ((n-1)l - dim W), and cutoff bounds across g=0..5 and l=0..7 (426 checks).
Verified Hodge-Deligne top (u,v)-bidegree polynomial coefficient invariance matching expected complex dimension for g=1, d=3, n=16, l=3, |S|=2.
Lean 4 BurelMotivicCurveEquidistribution.lean typechecked 20 theorems (0 bad axioms, CERT_SHA256 83b8027322e1416202d209d422b32be11781e1ac49f4bb3424cfedb42acfd556).
