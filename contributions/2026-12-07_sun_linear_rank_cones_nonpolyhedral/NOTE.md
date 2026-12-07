# Linear Rank Cones Are Not Polyhedral (arXiv:2612.07556)

- **Author:** Hua Sun (`cs.IT`, `math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_sun_linear_rank_cones_nonpolyhedral.py](verify_sun_linear_rank_cones_nonpolyhedral.py) — `91/91` exact field-free cycle configuration and `Fraction` chain-bound checks pass (`CERT_SHA256=a4b41c94aad437c40747eccf34049da786ea4bba0006385b7dd10f9ba1363d3d`).
  - Verifies Example `ex:nine` ($D=9, T(j)=j+5, M(j)=2j, \mathcal{S}=\{3,6\}, \mathcal{P}=\{3,4,5,6\}, V=1$) and Lemma `lem:witness` cycle family for $\mu=1..8$: $(D, S, P, V) = (3(2^\mu - 1), \mu, (D-1)/2, 1)$ with $v_\times = v_M = v_S = v_\cap = 0$ and $v_P = 1$.
  - Verifies Lemma `lem:parity` ($2P \le D + V$), Lemma `lem:chain` ($S \le D/2^L + L V$ for all $L=0..10$), and unbounded-$L$ separation proving non-polyhedrality of $\mathcal{C}_N(\Phi)$ for $N \ge 20$.
- **Lean 4.36.0 kernel:** [SunLinearRankConesNonpolyhedral.lean](lean/SunLinearRankConesNonpolyhedral.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
