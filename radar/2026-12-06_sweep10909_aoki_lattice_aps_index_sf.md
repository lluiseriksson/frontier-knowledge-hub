# Sweep #10909 — Lattice Domain-Wall Spectral Flow Formula for Non-Product Atiyah-Patodi-Singer Index (`arXiv:2602.12576`, Cycle #912)

- **Date:** 2026-12-06
- **Paper:** *Capturing the Atiyah-Patodi-Singer index from the lattice*, `arXiv:2602.12576` (`Lattice Gauge Theory, Atiyah-Patodi-Singer Index & K-Theoretic Spectral Flow`)
- **Contribution:** [#10360 — `contributions/2026-12-06_aoki_lattice_aps_index_sf/NOTE.md`](../contributions/2026-12-06_aoki_lattice_aps_index_sf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10939` | **Lemma ID:** `LEM-2026-12-06-333316271`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_aoki_lattice_aps_index_sf.py`, `-W error`, 32 exact domain-wall discrete eta-signature spectral flow and staple contour checks, sha256 `341abf69b5599faf9e10d691caa05cc8fbfe906b5dca4ca8b1be402e5bc4cc7f`) + Lean 4.36.0 (`AokiLatticeApsIndexSf.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `341abf69b5599faf9e10d691caa05cc8fbfe906b5dca4ca8b1be402e5bc4cc7f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Invertibility on the staple contour (Theorem goal): proves uniform invertibility of combined continuum-lattice Dirac operators along P for small lattice spacing a.
- Lattice-continuum APS index identity & eta formula (Theorem goalgoal, Corollary): proves sf[D - m kappa_t gamma] = sf[D_W - m kappa_t gamma] = -1/2 eta(D_W - m kappa gamma), plus mod-2 real APS extension.
