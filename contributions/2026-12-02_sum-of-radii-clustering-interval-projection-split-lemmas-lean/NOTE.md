# Sum-of-Radii Clustering: Constructive Lean 4 Formalization of the Interval, Projection & Split Lemmas (`arXiv:2612.01186`)

- **Original Paper:** Guilherme D. da Fonseca & Yan Gerard, *"Faster Sum-of-Radii Clustering with Few Balls"*, [arXiv:2612.01186](https://arxiv.org/abs/2612.01186) (2026), building on Akopyan–Brazitikos–Glazyrin (2018) and Goodman–Goodman (1945).
- **Attribution & Scope:** All geometric lemmas formalized here originate with da Fonseca & Gerard (`arXiv:2612.01186`). Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the Interval Lemma (`lem:interval`), the radius-weighted centroid slab bound and Projection Lemma (`lem:projection`), and the Split Lemma disconnection contrapositive (`lem:split`), paired with an exact zero-float pure-`ℚ` Python audit across overlapping, degenerate (length-0), tight-chain, and 2D/3D directional families.

## Verified Results

1. **Interval Lemma (`lem:interval` — `interval_lemma_completion_of_squares`):**
   For any finite family of closed intervals $I_i = [a_i, b_i]$ covering $[a, b]$ with width $w = b - a$, total length $L = \sum \ell_i \ge w$, and weighted moment $M = \sum \ell_i (b - c_i)$, the excess-multiplicity identity gives:
   $$2 M \le w^2 + 2 w (L - w) = L^2 - (L - w)^2 \le L^2,$$
   proved constructively over `Int` by completing the square (`L^2 - (w^2 + 2w(L-w)) = (L-w)^2 >= 0`).
2. **Centroid Slab Bound & Projection Lemma (`lem:projection`):**
   - `projection_centroid_slab_bound`: Combining `lem:interval` with $R = \sum \rho_X > 0$ proves the exact radius-weighted centroid slab bound $\langle g, u_i \rangle \ge 1 - R$ in every unit direction $u_i$ whose projected union is connected and reaches height $\ge 1$.
   - `projection_lemma_sum_of_radii_ge_one`: Whenever the origin lies in the convex hull of the projection directions ($\sum \lambda_i u_i = 0$, $\lambda_i \ge 0$, $\sum \lambda_i > 0$), averaging the slab bounds yields $0 \ge (\sum \lambda_i)(1 - R)$, forcing $R \ge 1$.
3. **Split Lemma Contrapositive (`lem:split` — `split_lemma_must_disconnect_some_direction`):**
   If a ball clustering has total sum of radii strictly less than the minimum enclosing ball radius ($R < 1$ after normalization), then at least one direction in the positive spanning set MUST have a disconnected projection.
4. **Pure-`ℚ` Python Audit (`verify_sum_of_radii_projection.py`):**
   - Exact piecewise coverage multiplicity $\nu(x) \ge 1$ and full equality/inequality chain across `6` interval families (including length-`0` degenerate intervals and tight non-overlapping chains attaining $L = w$).
   - Exact rational 2D and 3D (octahedral) projection-lemma & split-gap verification across `3` ball families.

## Reproducibility

- **Python (`0/0/0` AST audit, `SHA256-16: 20bd32929355c644`):**
  ```bash
  python -W error src/verify_sum_of_radii_projection.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/SumOfRadiiProjection.lean
  ```
