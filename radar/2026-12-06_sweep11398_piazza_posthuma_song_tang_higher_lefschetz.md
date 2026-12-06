# Sweep #11398 — Higher Lefschetz Fixed-Point Index Formula for Delocalized Cyclic Cocycles (`arXiv:2512.14318`, Cycle #956)

- **Date:** 2026-12-06
- **Paper:** *Higher Lefschetz formulas on Gamma-proper manifolds*, `arXiv:2512.14318` (`Equivariant Index Theory & Cyclic Cohomology`)
- **Contribution:** [#10736 — `contributions/2026-12-06_piazza_posthuma_song_tang_higher_lefschetz/NOTE.md`](../contributions/2026-12-06_piazza_posthuma_song_tang_higher_lefschetz/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11428` | **Lemma ID:** `LEM-2026-12-06-333316315`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_piazza_posthuma_song_tang_higher_lefschetz.py`, `-W error`, 311 exact Burghelea conjugacy-class b^2=0, Z_gamma/N_gamma index & prefactor checks, sha256 `e39b11202b991537421aa7fa7ec58fba1031128a8332095e59d98b78b038d4c2`) + Lean 4.36.0 (`PiazzaPosthumaSongTangHigherLefschetz.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e39b11202b991537421aa7fa7ec58fba1031128a8332095e59d98b78b038d4c2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Delocalized Characteristic Diagram (Section 1): proves homotopy commutativity linking Lott's complex C^*_gamma(Gamma) and C^*_lambda(C*Gamma, <gamma>) via extended Alexander-Spanier complexes.
- Growth-Free Higher Lefschetz Formula (Main Theorem): eliminates rapid-decay cocycle hypotheses using finite-propagation heat-kernel estimates to localize <Ind_c(D_V), Phi(tau(c))> onto M^gamma.
