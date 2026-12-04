# Cycle #392 (6,800 Milestone!) — arXiv:2612.05005: A Computational Approach to Counting the Number of Components of Surfaces

- **Author:** Chaeryn Lee
- **Target:** `arXiv:2612.05005` (`math.GT`) — *A Computational Approach to Counting the Number of Components of Surfaces*
- **Contribution Directory:** `contributions/2026-12-04_surface_components_count/`
- **Verifier:** `verify_surface_components_count.py` (pure Python stdlib + `fractions.Fraction`, **zero floats**, exact discrete pseudogroup Union-Find vs Agol–Hass–Thurston OCA reduction, exhaustive `400`-pair validation of `Lem. gcd_pattern` & `Lem. 2`, full 42-pairing continuous pseudogroup Table `o9_41176_pseudogroups` verification, `SL_2(Z)` Farey sector transforms `Alg. simplify_further` & Table `f0_simplified`, and exact $\tilde{a}_{o9_{41176}}(n) = \phi(n) + 1$ normal-surface census)
- **Formalization:** `SurfaceComponentsCount.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Discrete Orbit Counting Pseudogroups (`Lem. gcd_pattern`, `Lem. 2`, `Alg. 1`):**
   - Verified both canonical orientation-reversing (`{f, g, h}` on `[1, 2u+2v]`) and mixed (`{l, m, n}` on `[1, 2u+v]`) 3-pairing pseudogroups against exact Union-Find orbit counting across all `400` pairs `1 <= u, v <= 20`, matching `gcd(u, v)` in every case, plus exact reduction `v > u -> v - u` and `u > v -> (u - v, v)` preserving interval lengths and `gcd`.
2. **Full 42-Pairing Continuous Pseudogroup `F_0(N_8, N_{10})` (`Tab. o9_41176_pseudogroups`):**
   - Transcribed all `42` polynomial interval pairings of `F_0` acting on `[0, 20 x_0 + 22 x_1]` from Table 1 verbatim, checked non-negativity, pairing width equality `b(x) - a(x) == d(x) - c(x)`, and ran exact Union-Find on every lattice pair `1 <= x_0, x_1 <= 12`, confirming `orbits(F_0(x_0, x_1)) == gcd(x_0, x_1)` on all `144` surfaces.
3. **Farey-Cone Linear Transformations (`Alg. simplify_further`, `Tab. f0_simplified`):**
   - Verified all `8` sectors `X_1 .. X_8` cut by `x_2/x_1 in {0, 1/3, 1/2, 2/3, 1, 3/2, 2, 3, inf}`, proving `det = +-1` unimodularity (`gcd(t_0, t_1) == gcd(x_0, x_1)`) and verifying the simplified 3-pairing continuous pseudogroup in Table 2 produces `gcd(t_0, t_1)` orbits on concrete points in each sector.
4. **Irregular Surface Component Formula for `o9_{41176}` (`Thm. main_thorem`):**
   - Accounted all connected surfaces across the `5` least-weight faces `F_0..F_4`: `5` genus-2 vertex surfaces at `n = 1` (`a_tilde(1) = 5`), `1` genus-3 vertex surface `N_{15}` at `n = 2`, `x_0 N_{10} + N_{15}` (`x_1 = 1` along `F_1`) at `n = x_0 + 2 >= 3`, and `phi(n)` coprime pairs along `F_0` (`x_0 + x_1 = n`), proving `a_tilde_M(1) = 5` and `a_tilde_M(n) = phi(n) + 1` for `2 <= n <= 25` (`[5, 2, 3, 3, 5, 3, 7, 5, 7, 5, ...]`).
- **Certificate SHA-256:** `be1599c1eb7fba50f45565b7cc077f25d7a806d08e7a583b0c33d5865da7869b` (`OVERALL: ALL PASS`, `PY_EXIT=0`, `LEAN_EXIT=0`, `20/20`, `0 Classical.choice`).
