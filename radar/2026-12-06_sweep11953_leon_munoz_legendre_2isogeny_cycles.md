# Sweep #11953 — Supersingular Legendre Recurrence and Product-Trace Identity for 2-Isogeny Cycles (`arXiv:2611.36130`, Cycle #1066)

- **Date:** 2026-12-06
- **Paper:** *A recurrence characterization of supersingular Legendre curves and a product-trace identity for 2-isogeny cycles*, `arXiv:2611.36130` (`Arithmetic Geometry, Elliptic Curves & Isogeny Cryptography`)
- **Contribution:** [#11222 — `contributions/2026-12-06_leon_munoz_legendre_2isogeny_cycles/NOTE.md`](../contributions/2026-12-06_leon_munoz_legendre_2isogeny_cycles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11983` | **Lemma ID:** `LEM-2026-12-06-333316425`
- **Verification:** **CLEAN PASS** — 119 zero-float exact-Q/Z checks pass (SHA-256 `1746c5dc7760d18df08188b442cc67a8f7ddd769558c2cf442ee7226a8539d66`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- All-Branch F_{p^2} Supersingularity Criterion (Thm. A): relates sign choices in v_{n+1}^2 = (v_n+v_n^{-1})/2 to finite-field AGM graphs where ordinary components cannot trap all branches.
- Cycle Product-Trace Quadratic Identity (Thm. B): transports an order-4 point around the N-cycle to pin t == 1 (mod 4) and 2^N omega^2 - t omega + 1 = 0 from the differential pullback 2^N omega.
