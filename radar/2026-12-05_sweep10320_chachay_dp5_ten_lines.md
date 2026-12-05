# Sweep #10320 — Quadratically Enriched Count 2 + 4h of 10 Lines on Degree-5 Del Pezzo Surfaces (`arXiv:2607.29194`, Cycle #768)

- **Date:** 2026-12-05
- **Paper:** *A quadratically enriched count of lines on a smooth del Pezzo surface of degree 5*, `arXiv:2607.29194` (`Motivic Enumerative Geometry, Chow-Witt Groups & Del Pezzo Surfaces`)
- **Contribution:** [#9858 — `contributions/2026-12-05_chachay_dp5_ten_lines/NOTE.md`](../contributions/2026-12-05_chachay_dp5_ten_lines/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10350` | **Lemma ID:** `LEM-2026-12-05-333316127`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_chachay_dp5_ten_lines.py`, `-W error`, 38 exact GW(k)-Euler/Petersen/Bott-residue checks, sha256 `216cb8c81502fef66fdc59fdd64fd128271674b90b8e68b362c2294bedd5fd4d`) + Lean 4.36.0 (`ChachayDp5TenLines.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `216cb8c81502fef66fdc59fdd64fd128271674b90b8e68b362c2294bedd5fd4d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal quintic del Pezzo line count (`THO - classe euler dP 5`): deg^{CW} e(E) = 2 + 4h in GW(k), generalizing Kass-Wickelgren's cubic surface count.
- Petersen & V_5 incidence model: realizes lines cleanly over P^2 ~= Hilb_{line}(V_5) without assuming rational blowup points.
- Oriented Schubert & Bott residue: computes Chow-Witt Euler degrees via N_{SL_2}-equivariant localization.
