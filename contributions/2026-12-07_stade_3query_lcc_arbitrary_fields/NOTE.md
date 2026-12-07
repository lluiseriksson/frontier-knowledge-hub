# A Simple 3-Query Locally Correctable Linear Code Over Arbitrary Fields (arXiv:2612.07561)

- **Author:** Jack Stade (`cs.CC`, `math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_stade_3query_lcc_arbitrary_fields.py](verify_stade_3query_lcc_arbitrary_fields.py) — `68/68` exact coordinate-coupling and `Fraction` bound checks pass (`CERT_SHA256=a8c3c7e8c0c6a9cadd9109d7e4b4d0ff5c1909dc82e9f63b74be3142c55ac895`).
  - Exhaustively verifies the coordinate coupling $x = y - (k-1)z + kw$ with $y, z, w \in \{0, \dots, k-1\}$, exact uniformity of $y$ and $z$, exact $w$-marginal weights, and exact $3$-query reconstruction $f(\mathbf{x}) = f(\mathbf{y}) - (k-1)f(\mathbf{z}) + k f(\mathbf{w})$ on degree-$1$ homogeneous linear codes over arbitrary abelian groups $G$ ($k=2..15$).
  - Verifies Lemma `lem:correctorcalc` and Theorem `thm:correctability` for $k = 5n, \delta = 1/60$ across $n=1..24$: exact rational success probability $((5n-1)/(5n))^n - 3/60 \ge 4/5 - 1/20 = 3/4$.
- **Lean 4.36.0 kernel:** [Stade3QueryLccArbitraryFields.lean](lean/Stade3QueryLccArbitraryFields.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
