# Sweep #10297 — Two-Point Krull-Dim-1 Rings Refuting Non-Noetherian Weibel K-Vanishing (`arXiv:2608.16066`, Cycle #745)

- **Date:** 2026-12-05
- **Paper:** *Some explicit counter-examples to Weibel's conjecture*, `arXiv:2608.16066` (`Negative Algebraic K-Theory & Valuative Dimension`)
- **Contribution:** [#9835 — `contributions/2026-12-05_weibel_conjecture_counterexamples/NOTE.md`](../contributions/2026-12-05_weibel_conjecture_counterexamples/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10327` | **Lemma ID:** `LEM-2026-12-05-333316104`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_weibel_conjecture_counterexamples.py`, `-W error`, 57 exact Krull-vs-valuative/Bass-contraction/CW-sphere checks, sha256 `c6cd2bba037af41e6231e938f815827944e07110e58689fd12266bc6a5458703`) + Lean 4.36.0 (`WeibelConjectureCounterexamples.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c6cd2bba037af41e6231e938f815827944e07110e58689fd12266bc6a5458703`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Arbitrary negative-K persistence (`Main Theorem`): builds R = colim R_lambda of Krull dim 1 with exactly 2 prime ideals and K_{-d}(R) ~= Z for every d >= 2.
- Sharpness at d = 1 (`Remark rema:dequals1v2`): proves Krull dim 0 with K_{-1}(R) != 0 is impossible via nilinvariance, absolute flatness, and Sabbagh coherence.
- Polyhedral Riemann-Zariski construction: glues regular filtered colimits along an infinite-faced approximation of S^{d-1} inside D^d/partial D^d = S^d.
