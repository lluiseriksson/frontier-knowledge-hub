# Sweep #10910 — Quantitative Partitioned Manifold Index Theorem & Optimal Noncompact Gromov Band-Width Inequality (`arXiv:2602.06666`, Cycle #913)

- **Date:** 2026-12-06
- **Paper:** *Quantitative partitioned index theorem and noncompact band-width*, `arXiv:2602.06666` (`Quantitative Index Theory, Noncompact Band-Width & Coarse Geometry`)
- **Contribution:** [#10361 — `contributions/2026-12-06_hochs_wang_quant_partitioned_bandwidth/NOTE.md`](../contributions/2026-12-06_hochs_wang_quant_partitioned_bandwidth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10940` | **Lemma ID:** `LEM-2026-12-06-333316272`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hochs_wang_quant_partitioned_bandwidth.py`, `-W error`, 156 exact rational pi-bracket band-width constant and Roe propagation checks, sha256 `196e56328f3b05b48c2b3672edf309a1e89b5fe09a2fd16e1eacf849f456d007`) + Lean 4.36.0 (`HochsWangQuantPartitionedBandwidth.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `196e56328f3b05b48c2b3672edf309a1e89b5fe09a2fd16e1eacf849f456d007`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Quantitative partitioned manifold index theorem (Theorem thm:quantitativeIndex): localizes Callias partitioned index to K_*(C*(M)) without requiring coarse-metric equivalence on the interior.
- Noncompact Gromov band-width inequality (Theorem thm band width intro): extends optimal bound inf Sc_g <= 4 pi^2 (n-1)/(n l^2) to possibly noncompact Spin Riemannian bands.
