# Sweep #9812 — The Oka Principle for Etale Chow Groups on Complex Banach Algebras (`arXiv:2609.09871`, Cycle #705)

- **Date:** 2026-12-05
- **Paper:** *The Oka principle for étale Chow groups*, `arXiv:2609.09871` (`Motivic Cohomology & Banach Algebras (Taylor's Problem / Oka Principle)`)
- **Contribution:** [#9428 — `contributions/2026-12-05_oka_etale_chow_banach/NOTE.md`](../contributions/2026-12-05_oka_etale_chow_banach/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9842` | **Lemma ID:** `LEM-2026-12-05-333316064`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_oka_etale_chow_banach.py`, `-W error`, 42 exact arithmetic-fracture/Adams-Vandermonde/Betti checks, sha256 `5298cfc8e67134d909f179af5dd44a5c29f35aecd5a539b22200f8f1ee63c78c`) + Lean 4.36.0 (`OkaEtaleChowBanach.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5298cfc8e67134d909f179af5dd44a5c29f35aecd5a539b22200f8f1ee63c78c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Answer to Taylor's Problem 1 (`Theorem main`): for every complex Banach algebra `A` and `q >= 0`, `CH^q_et(A) ~= H^{2q}_Bet(Sp(A); Z)`, lifted to all rings by `R |-> CH^q_et(R otimes_Z Q)` preserving filtered colimits.
- Arithmetic fracture decomposition (`Lemma fiber`, `Theorems main-q-1, main-q-2, main-p`): establishes rational iso on `H^{2q}` / surjection on `H^{2q-1}` and full mod-`p` equivalence `F_p(q)^Lic(A) ~= Gamma_Bet(Sp(A); F_p(q))` in `D(F_p)` for all primes `p`.
- Why ordinary Chow groups fail (`Section s:ordinary`): `CH^0` (Shilov) and `CH^1 ~= Pic` (Forster) hold, whereas ordinary `CH^q` fails already at weight `q = 2` without étale sheafification.
