# A note on finite length for GL_2 (arXiv:2611.20896)

- **Authors:** Andrea Dotto, Daniel Le, Bao Viet Le Hung (`math.NT`, `math.RT`)
- **Pure-stdlib zero-float verifier:** [verify_dotto_le_lehung_gl2_finite_length.py](verify_dotto_le_lehung_gl2_finite_length.py) — `136/136` exact-Q checks pass (`CERT_SHA256=7e1a46d0106c5c9448ee79c5d10cd6651b7a2eabeb00d831a850f57b766df555`).
  - Verifies Lemma `lem:Serre subcategory` ($J^i \mathrm{gr}\, N_1 = 0,\, J^j \mathrm{gr}\, N_2 = 0 \implies J^{i+j}\mathrm{gr}\, M = 0$ over Noetherian $\mathrm{gr}_\omega \Lambda$), Lemma `lem:finite implies semisimple` ($|\mathrm{GL}_2(F)/F^\times \mathrm{SL}_2(F)| = 4$ coprime to $p > 2$, torus expansion $t^{-n} U^\circ t^n = U$, Weyl conjugation generating $\mathrm{SL}_2$), and Theorem `thm:main` $Z$-finiteness equivalence.
- **Lean 4.36.0 kernel:** [DottoLeLehungGl2FiniteLength.lean](lean/DottoLeLehungGl2FiniteLength.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
