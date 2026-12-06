# Sweep #10845 — Canonical P^1-Motivic Gysin Map gys(i): X -> Th_Y(N_i) in Annala-Hoyois-Iwasa Spectra MS_S (`arXiv:2604.24888`, Cycle #848)

- **Date:** 2026-12-06
- **Paper:** *The P^1-motivic Gysin map*, `arXiv:2604.24888` (`Non-A^1-Invariant Motivic Homotopy Theory, P^1-Spectra & Gysin Maps`)
- **Contribution:** [#10296 — `contributions/2026-12-06_tang_p1_motivic_gysin/NOTE.md`](../contributions/2026-12-06_tang_p1_motivic_gysin/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10875` | **Lemma ID:** `LEM-2026-12-06-333316207`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_tang_p1_motivic_gysin.py`, `-W error`, 664 exact codimension/normal-bundle/projective-normalization checks, sha256 `b6efe261d47d4129a75eada4693602947205bfffb004f5e0619a6a5889119fa7`) + Lean 4.36.0 (`TangP1MotivicGysin.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b6efe261d47d4129a75eada4693602947205bfffb004f5e0619a6a5889119fa7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal non-A^1 Gysin map (Theorem gysin-introduction): gys(i): X -> Th_Y(N_i) in MS_S unifies Hodge, crystalline, and prismatic Gysin maps.
- Functorial axioms (Theorem gysin-properties-introduction): satisfies symmetric monoidality, projective normalization, and composition via nested derived blowups.
- A^1-invariance diagnostic: quotient comparison P^1/A^1 -> P^1/0 fails to be an equivalence without A^1-invariance.
