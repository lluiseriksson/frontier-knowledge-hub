# Sweep #10308 — Failure of Finite-Coefficient Gersten Injectivity in Ramified Mixed Characteristic (`arXiv:2608.05005`, Cycle #756)

- **Date:** 2026-12-05
- **Paper:** *Finite-coefficient Gersten injectivity fails in ramified mixed characteristic*, `arXiv:2608.05005` (`Algebraic K-Theory, Mixed Characteristic & Gersten Conjecture`)
- **Contribution:** [#9846 — `contributions/2026-12-05_ramified_gersten_counterexample/NOTE.md`](../contributions/2026-12-05_ramified_gersten_counterexample/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10338` | **Lemma ID:** `LEM-2026-12-05-333316115`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ramified_gersten_counterexample.py`, `-W error`, 130 exact ramified-DVR/K_2-mod-3/A_2-singularity checks, sha256 `3dc55684818e80bf6129ef01e8e268e308be821b533608588f8a1eaa3ab3cc3a`) + Lean 4.36.0 (`RamifiedGerstenCounterexample.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `3dc55684818e80bf6129ef01e8e268e308be821b533608588f8a1eaa3ab3cc3a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Ramified counterexample (`Feld`): constructs a nonzero kernel element pushed forward from y = 0 in K_2(A; Z/3).
- A_2 singularity resolution (`uv = y^3`): adjoining third root of unity zeta splits the divisor y = 0 to produce a non-trivial 3-torsion Picard class.
- Sharp optimality: contrasts with smooth/unramified Panin-Bloch-Ogus injectivity.
