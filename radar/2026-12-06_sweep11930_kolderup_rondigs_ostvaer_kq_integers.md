# Sweep #11930 — Hermitian K-Groups and Higher Witt Ring of Z via Very Effective Slices (`arXiv:2509.16404`, Cycle #1043)

- **Date:** 2026-12-06
- **Paper:** *Hermitian K-theory and Milnor-Witt motivic cohomology over Z*, `arXiv:2509.16404` (`Algebraic & Hermitian K-Theory, Motivic Homotopy Theory & Arithmetic Geometry`)
- **Contribution:** [#11199 — `contributions/2026-12-06_kolderup_rondigs_ostvaer_kq_integers/NOTE.md`](../contributions/2026-12-06_kolderup_rondigs_ostvaer_kq_integers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11960` | **Lemma ID:** `LEM-2026-12-06-333316402`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_kolderup_rondigs_ostvaer_kq_integers.py`, `-W error`, 690 checks: exact Bernoulli denominators w_{2m} via Von Staudt-Clausen & (8,4)-Bott / KW_Z quadratic xi checks) + Lean 4.36.0 (`KolderupRondigsOstvaerKqIntegers.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5c44350d82cbdf5b4db85b34fdd0cbd056bc31d32ab9ba604cd84034222ef944`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Full KQ_Z Coefficient Table (Thm. thm:coeff-KQZ): extends very effective Milnor-Witt slices to Dedekind arithmetic schemes and solves E_2 differentials via motivic Steenrod operations and Wood sequences.
- Higher Witt Ring of Z (Thm. thm:coeff-KW): proves pi_{*+(*)} KW_Z ~= Z[alpha^{+-1}, eta^{+-1}, xi]/(2xi, xi^2), explaining the (Z, Z/2, 0, 0) higher Witt periodicity.
