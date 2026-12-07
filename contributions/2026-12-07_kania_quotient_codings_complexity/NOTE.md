# Quotient Codings and Descriptive Complexity of Algebraic and Analytic Structures (arXiv:2604.15843)

- **Author:** Tomasz Kania (`math.LO`, `math.OA`)
- **Pure-stdlib zero-float verifier:** [verify_kania_quotient_codings_complexity.py](verify_kania_quotient_codings_complexity.py) — `143/143` exact checks pass (`CERT_SHA256=9e3c548195e0caaf32bb8f890de8ba24ed1eb442f8cbf60e78a23d8cb143bb06`).
  - Constructs the explicit Pauli tensor realization of Lemma `lem:matrix-CAR-family` into $D = \bigotimes M_2$ across all $16$ masks $x \in \{0,1\}^4$, verifying exact quotient dimensions $\dim(A/K_x) = 4^r = \dim M_{2^r}$ via exact rational RREF, commutativity iff $r=0$ ($\Pi^0_1$ witness), traceless generators, and HS commutator separation in `thm:finite-dimensional-Cstar`.
- **Lean 4.36.0 kernel:** [KaniaQuotientCodingsComplexity.lean](lean/KaniaQuotientCodingsComplexity.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
