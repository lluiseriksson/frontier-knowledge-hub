# Sweep #10885 — Triviality of Chow Groups, Chow-Witt Groups & Vector Bundles Over Koras-Russell 3-Folds of Third Kind (`arXiv:2603.10181`, Cycle #888)

- **Date:** 2026-12-06
- **Paper:** *Vector bundles over certain Koras-Russell threefolds of the third kind*, `arXiv:2603.10181` (`Algebraic Vector Bundles, Chow/Chow-Witt Vanishing & Koras-Russell Threefolds`)
- **Contribution:** [#10336 — `contributions/2026-12-06_syed_koras_russell_third_kind/NOTE.md`](../contributions/2026-12-06_syed_koras_russell_third_kind/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10915` | **Lemma ID:** `LEM-2026-12-06-333316247`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_syed_koras_russell_third_kind.py`, `-W error`, 75 exact G_m-action quasi-homogeneous weight/branched-cover/torsion checks, sha256 `5a460ff7c44d50258b513b67244e6619b4a480a9b3ed6665e0d7bd6dedd59b05`) + Lean 4.36.0 (`SyedKorasRussellThirdKind.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5a460ff7c44d50258b513b67244e6619b4a480a9b3ed6665e0d7bd6dedd59b05`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Rational & CH^3 vanishing (Theorem Chow-3): realizes Y as a cyclic cover of a first-kind threefold using unique divisibility of CH^3.
- Integral CH^1, CH^2 & vector bundle triviality (Theorem Chow-1-2, Cor. VB): combines cyclic covers over A^3 with orders a_2, a_3 to eliminate all prime torsion.
- Chow-Witt vanishing (Theorem 3): proves CHtilde^i(Y, L) = 0 (i=1,2,3) via Totaro's Nisnevich-I^j sequence when a_1 is odd.
