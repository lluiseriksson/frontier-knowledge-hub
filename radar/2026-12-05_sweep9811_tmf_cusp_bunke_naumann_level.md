# Sweep #9811 — Joint Annihilation & Level-3 Bunke-Naumann Invariants for TMF_0(N) (`arXiv:2609.11924`, Cycle #704)

- **Date:** 2026-12-05
- **Paper:** *Cusp restrictions and Bunke--Naumann invariants with level structure*, `arXiv:2609.11924` (`Chromatic Homotopy Theory & Modular Forms (TMF / Bunke-Naumann)`)
- **Contribution:** [#9427 — `contributions/2026-12-05_tmf_cusp_bunke_naumann_level/NOTE.md`](../contributions/2026-12-05_tmf_cusp_bunke_naumann_level/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9841` | **Lemma ID:** `LEM-2026-12-05-333316063`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_tmf_cusp_bunke_naumann_level.py`, `-W error`, 95 exact q-expansion/cusp-residue/mod-48 stem checks, sha256 `6ae2f0333df9373f5fc64781f2822045068a5c12b12b89f28466b5e7cd202659`) + Lean 4.36.0 (`TmfCuspBunkeNaumannLevel.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6ae2f0333df9373f5fc64781f2822045068a5c12b12b89f28466b5e7cd202659`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- All-cusp annihilation (`Thm thm:main (i), (v)`): for every `N > 1` and `h in M^!_{4K}(SL_2(Z); Z)`, `[h / 2] = 0` in the joint all-cusp value group of `Phi_N^partial: TMF_0(N) -> K_N^partial`, forcing `b_N^partial(iota_N(a a')) = 0` for `a in pi_{8k+1} TMF`, `a' in pi_{8k'+2} TMF`.
- Level-3 `nu * delta^m` torsion detection (`Thm thm:main (ii)-(iv)`): `Tor pi_{48m+3} TMF_0(3) = Z/2{nu * delta^m}` with zero torsion in stems `48m + {11, 19, 27, 35, 43}`, and `b_3^partial(nu * delta^m) = rho_{3,6m}^partial([E_2 * Delta^{2m} / 24])` has exact order `2`.
- Exact cusp parity mechanism: `(p E_2(q^p) - E_2(q)) / (p - 1) == 1 (mod 2)` (`p in {3,5,7,13}`) and `(E_2 - 1)/24 in Z[[q]]` witness both all-cusp annihilation and order-2 residue non-vanishing.
