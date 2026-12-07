# Foams with flat connections and algebraic K-theory (arXiv:2405.14465)

- **Authors:** David Gepner, Mee Seong Im, Mikhail Khovanov (`math.KT`, `math.AT`, `math.GT`)
- **Pure-stdlib zero-float verifier:** [verify_gepner_im_khovanov_foams_ktheory.py](verify_gepner_im_khovanov_foams_ktheory.py) — `42/42` exact-Q checks pass (`CERT_SHA256=621a5a05df93a9a917a61b27b972020d9eec3a9d00fa848eabf5ac03ca474c43`).
  - Verifies signed $0$-foam cobordism invariants $\gamma_{0,R} : \mathrm{Cob}_0(R) \to K_0(R)$ (`prop_iso_Groth`, `prop_iso_plus`), planar $1$-foam holonomy & Steinberg/Whitehead generator relations underlying $\mathrm{Cob}_1^1(R) \cong K_1(R)$ (`thm_gamma_iso`), and the transposition quotient map $\tau : K_0(R) \to K_1(R)$ in commutative diagram `eq_CD` (`thm_cob_quotient`).
- **Lean 4.36.0 kernel:** [GepnerImKhovanovFoamsKtheory.lean](lean/GepnerImKhovanovFoamsKtheory.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
