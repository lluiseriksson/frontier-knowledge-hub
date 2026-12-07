# A new family of abelian difference sets disproving the multiplier conjecture (arXiv:2612.07668)

- **Author:** Lukas Kolsch (`math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_kolsch_difference_set_multiplier.py](verify_kolsch_difference_set_multiplier.py) — `273/273` exact integer checks pass (`CERT_SHA256=a76eaa4f3a4399d52f87a62f9b247390bdd258927d62651d5b8f51e619f15cac`).
  - Explicitly constructs the $\mathbb{F}_{256}/\mathbb{F}_{16}$ trace relative difference set $R \subset C_{255}$ (`thm:classical-rds`), verifies `lem:offsets`, constructs the concrete $(765, 192, 48)$ difference set $D \subset \mathbb{F}_3^2 \times C_{85}$ (`thm:differenceset`), verifies all $764$ nonzero difference counts equal $\lambda=48$, proves $\ell = 2 \mid n = 144$ with $\gcd(2, 765) = 1$, and checks directly that $2 D$ is not a translate of $D$ (`thm:counterexample`), refuting Hall–Ryser (1951).
- **Lean 4.36.0 kernel:** [KolschDifferenceSetMultiplier.lean](lean/KolschDifferenceSetMultiplier.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
