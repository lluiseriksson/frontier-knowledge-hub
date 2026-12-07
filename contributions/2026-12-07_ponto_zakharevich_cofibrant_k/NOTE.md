# A Cofibrant Model of Waldhausen K-Theory (arXiv:2607.10886)

- **Authors:** Kate Ponto, Inna Zakharevich (`math.KT`, `math.AT`)
- **Pure-stdlib zero-float verifier:** [verify_ponto_zakharevich_cofibrant_k.py](verify_ponto_zakharevich_cofibrant_k.py) — `1091/1091` exact checks pass (`CERT_SHA256=83d017db1ee9a9930085b5e287249a05d51a85a0afd04c332d420e8d66b02524`).
  - Exhaustively verifies Lemma `lem:d_latching`(1) unique shuffle coset factorization $\gamma = \gamma'(\tau, \rho)$ and Lemma `lem:d_latching`(2) shuffle composition $\gamma(\tau, 1) = \gamma'(1, \rho)$ across $\Sigma_2 \dots \Sigma_5$.
  - Verifies Lemma `lem:Lambda_well_defined` $\Sigma_4$-coset invariance, Example `ex:i_trivial` $i$-triviality trichotomy, Corollary `ex:K_not_projective` non-projective $\Sigma_2$-fixed witness `((A,A),(A,B))` over finite chain posets `{0,1}` vs `{0,1,2}` ($20$ valid squares: $9$ both-trivial, $7$ unlatched with $5$ $\Sigma_2$-fixed).
- **Lean 4.36.0 kernel:** [PontoZakharevichCofibrantK.lean](lean/PontoZakharevichCofibrantK.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
