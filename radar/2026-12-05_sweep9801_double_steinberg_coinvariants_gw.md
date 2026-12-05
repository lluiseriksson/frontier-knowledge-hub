# Sweep #9801 — Double Steinberg Coinvariants & Grothendieck-Witt Group for SL_n(F) (`arXiv:2609.39991`, Cycle #694)

- **Date:** 2026-12-05
- **Paper:** *Double Steinberg coinvariants for special linear groups*, `arXiv:2609.39991` (`Algebraic K-Theory & Homological Stability / Grothendieck-Witt Theory`)
- **Contribution:** [#9417 — `contributions/2026-12-05_double_steinberg_coinvariants_gw/NOTE.md`](../contributions/2026-12-05_double_steinberg_coinvariants_gw/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9831` | **Lemma ID:** `LEM-2026-12-05-333316053`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_double_steinberg_coinvariants_gw.py`, `-W error`, 39 exact Grothendieck-Witt/Bykovskii/root-of-unity checks, sha256 `538a9f4c16fb1dfd2bb698f91fa2d3265d5fc5fc447310c62e6d8de619d9099d`) + Lean 4.36.0 (`DoubleSteinbergCoinvariantsGw.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `538a9f4c16fb1dfd2bb698f91fa2d3265d5fc5fc447310c62e6d8de619d9099d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Rank-2 Grothendieck-Witt theorem (`Theorem A`): proves `(St^2_2(F))_{SL_2(F)} ~= GW(F)`, recovering the bilinear form presentation `<a> + <b> = <a+b> + <ab(a+b)>` from Bykovskii Steinberg relations.
Higher rank & rational indecomposables (`Theorems B & C`): establishes `(St^2_n(F))_{SL_n(F)}` as a quotient of `Z[F^x / (F^x)^n]` (`Z (+) {n-torsion}` when `-1 in (F^x)^n`) with `Q[St^2(F)_{SL(F)}]_n x Q = I(F) x Q` at `n = 2` and `0` for `n >= 3`.
Slope-2 `E_2`-homology realization (`Theorem D`): identifies `H^{E_2}_{n, d}(BSL(F)) ~= H~_{d-(2n-2)}(SL_n(F); St^2_n(F))`, verified across `39` exact symbolic `GW` and finite-field checks.
