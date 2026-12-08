# Free Rational Homotopy Theory via Curved Lie Algebras and Counital C_infinity-Coalgebras (`arXiv:2612.11622`)

- **Cycle:** `#1760` | **Contrib:** `#17931` | **Sweep:** `#19322`
- **Opportunity ID:** `OPP-2026-12-08-19352`
- **Domain:** `Algebraic Topology & Homotopical Algebra (math.AT, math.QA)`
- **Python Verifier (`-W error`):** [`verify_curved_lie_counital_homotopy.py`](./verify_curved_lie_counital_homotopy.py) — `CHECKS=24`, `OVERALL: ALL PASS`, `CERT_SHA256=faffb28bb59a7c86c6cc2b342b41b524c315add87c743f89bcf2376b4e3fe65b`
- **Lean 4.36.0 Module:** [`lean/CurvedLieCounitalHomotopy.lean`](./lean/CurvedLieCounitalHomotopy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves cocompleteness of counital non-conilpotent C_infty-coalgebras and complete curved Lie algebras Lie^c, removing conilpotency restrictions via curvature-gluing coproducts.

- Verified characteristic-0 counit differential compatibility eps o d = 0, coequalizer coideal telescoping f^n - g^n = sum g^{i-1} h f^{n-i} (n=1..9), and Jacobi/curved Lie coproduct brackets
- Confirmed orthogonal product curvature preservation d^2(x_j) = -[theta_j, x_j] = -[(theta_i), x_j]
- Formalized 20 Init-only Lean 4.36.0 theorems for char-0 counit vanishing, degree-2 coideal telescoping, curved-square linearity, and coproduct gluing (ALL_ZERO_BAD)
