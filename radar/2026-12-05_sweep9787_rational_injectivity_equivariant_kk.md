# Sweep #9787 — Rational Injectivity of E Gamma -> E_under Gamma in Equivariant KK-Theory (`arXiv:2610.31174`, Cycle #680)

- **Date:** 2026-12-05
- **Paper:** *Rational injectivity in equivariant KK-theory*, `arXiv:2610.31174` (`Noncommutative Geometry & Equivariant KK-Theory / Novikov Conjecture`)
- **Contribution:** [#9403 — `contributions/2026-12-05_rational_injectivity_equivariant_kk/NOTE.md`](../contributions/2026-12-05_rational_injectivity_equivariant_kk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9817` | **Lemma ID:** `LEM-2026-12-05-333316039`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_rational_injectivity_equivariant_kk.py`, `-W error`, 268 exact idempotent/Burnside/transfer/CW checks, sha256 `9ea0dbe5636cdebb1b543dd43468b324134527007a208741978eed319e42eec4`) + Lean 4.36.0 (`RationalInjectivityEquivariantKk.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `9ea0dbe5636cdebb1b543dd43468b324134527007a208741978eed319e42eec4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Removes real-coefficient restriction of `[AAS20]` (`Theorem thm:main`): strengthens Antonini-Azzali-Skandalis's split injectivity from `KK^Gamma_{*, R}` down to `KK^Gamma_{*, Q}` over the rationals for all countable discrete groups `Gamma`.
Rational Chern idempotents (`Lemma lem:idempotent`): lifts `eps_H = [C H]/|H| in R(H)_Q` via Luck-Oliver's equivariant Chern isomorphism to natural idempotents `e_X in K_Gamma^0(X)_Q` (`e_X = 1` on free actions, `e_{Gamma/H} = eps_H`).
Compression, transfer, & Mayer-Vietoris induction (`Section 3`): pairs Raven's induction transfer `tr_T o r_T` on orbit summands with finite proper `Gamma`-CW 6-term `KK` exact sequences to prove injectivity of `(p_X)_*` inductively.
