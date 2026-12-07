# Sweep #17207 — Subrings Z^n HNF & Zeta (`arXiv:2612.06372`, Cycle #1425)

- **Date:** 2026-12-07
- **Paper:** *Subrings of prime-power index and modular forms*, `arXiv:2612.06372` (`math.NT`)
- **Contribution:** [#16095 — `contributions/2026-12-07_subring_hnf_zeta_polynomiality/NOTE.md`](../contributions/2026-12-07_subring_hnf_zeta_polynomiality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17237` | **Lemma ID:** `LEM-2026-12-07-333316784`
- **Verification:** **CLEAN PASS** — verify_subring_hnf_zeta_polynomiality.py verified Z^2 and Z^3 HNF subring counts f_3(p^2)=4, f_3(p^3) growth [6,7], and alpha_0=(3,3,2,2,2,2,1,1,1) sum 17 (SHA-256 `8fce278023217a77be98fed707adabfd7b4c81e6895357462beda8b9d0305959`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized composition `alpha_0` length 9 / sum 17 (`n=10, e=17`, `thm:main`), `listSum_append`, `allPos_append`, HNF identity/Hadamard predicate, and `diag_prod_index_add` in zero-axiom Lean 4.36.0.
- Verified HNF unital subring counts for `Z^2` and `Z^3` at prime powers `p^e` matching Liu's irreducible convolution formula (`f_3(p^2) = 4`).
- Verified polynomial growth `[6, 7]` at `e = 3` cleanly in pure integer Python arithmetic.
