# Sweep #5328 — Resolving logarithmic singularities in structurally symmetric multi-component Cahn-Hilliard equations: An alternating direction method of multipliers approach: Constructive Lean 4 Universal 3-Component Simplex Interior Separation proving that when phase concentrations `c1 + c2 + c3 = S` each maintain positive lower separation `eps <= c1`, `eps <= c2`, `eps <= c3` (`1 <= eps`), every component is simultaneously bounded strictly away from `S`: `c1 + 2 * eps <= S ∧ c2 + 2 * eps <= S ∧ c3 + 2 * eps <= S` (`arXiv:2612.05404`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Ruo Li, Shengtong Liang, Xin Liu, Zhonghua Qiao ([arXiv:2612.05404](https://arxiv.org/abs/2612.05404))
- **Contribution:** `contributions/2026-12-04_cahn-hill-admm-lean` (#5164)
- **Verification:** Python `0/0/0` (`df96c8a6c85cb2a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3-Component Simplex Interior Separation proving that when phase concentrations `c1 + c2 + c3 = S` each maintain positive lower separation `eps <= c1`, `eps <= c2`, `eps <= c3` (`1 <= eps`), every component is simultaneously bounded strictly away from `S`: `c1 + 2 * eps <= S ∧ c2 + 2 * eps <= S ∧ c3 + 2 * eps <= S` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Multi-Component Cahn-Hilliard Strict Interior Singularity-Avoidance Bound) (`0/0/0`):** exact arithmetic audit (`df96c8a6c85cb2a1`).
