# The Complexity of Discrete Colonel Blotto Games (`arXiv:2612.00487`): Unconditional Exact Sharpening of `lem:model:deficits` & Constructive Lean 4 Proofs of `lem:model:adjacent`

- **Original Paper:** Martin Bichler & Abheek Ghosh, *"The Complexity of Discrete Colonel Blotto Games"*, [arXiv:2612.00487](https://arxiv.org/abs/2612.00487) (December 2026).
- **Author Attribution & Provenance:** All game-theoretic definitions, PPAD-completeness reductions, PTAS algorithms, and the original statements of `eq:model:share`, `lem:model:support`, `lem:model:adjacent`, and `lem:model:deficits` belong exclusively to Martin Bichler and Abheek Ghosh. Our contribution is:
  1. An **unconditional exact identity and strict sharpening** of Lemma `lem:model:deficits`, replacing $\sum_{j=1}^H |d_j - d_{j-1}| \le 2g/\beta$ by the exact identity
     $$\sum_{j=1}^H |d_j - d_{j-1}| + d_0 + d_H + 2\sum_{j=1}^H \min(d_j, d_{j-1}) = 2\sum_{j=0}^H d_j \le \frac{2g}{\beta}$$
     with an exact equality characterization ($d_0 = d_H = 0$ and no two adjacent positive entries);
  2. A constructive, zero-`Classical.choice` Lean 4.36.0 formalization of this sharpened deficit bound and of Lemma `lem:model:adjacent` (exact even-$H$ prefix-sum recovery & uniqueness);
  3. An exact zero-float Python audit of `lem:model:adjacent` (`L^1` stability + worst-case sharpness), `lem:model:deficits` across `48` zero-sum game profiles, `eq:model:share` polynomial tie-breaking integration, and `lem:model:support` Carathéodory/BFS support reduction (`10 -> 7 <= mB = 9`).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/ColonelBlottoLemmas.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `< 3s`):

1. **`lem_model_deficits_exact_identity_and_sharpening`** (`[propext, Quot.sound]`) — Proves for EVERY list `d : List Nat` of nonnegative deficits:
   - Exact identity: `adjTV d + headN d + lastN d + 2 * adjMinSum d = 2 * sumN d`,
   - Endpoint-sharpened bound: `adjTV d + headN d + lastN d <= 2 * sumN d`,
   - Exact tightness iff: `adjTV d = 2 * sumN d  <->  headN d = 0 ∧ lastN d = 0 ∧ adjMinSum d = 0`.
2. **`lem_model_deficits_maximin_gap_bound`** (`[propext, Quot.sound]`) — Proves the cleared-denominator maximin duality-gap bound of **Lemma `lem:model:deficits`**: if every row has weight `w_j >= beta` and weighted deficit `dotN ws ds <= g`, then `beta * sumN ds <= g` AND `beta * (adjTV ds + headN ds + lastN ds + 2 * adjMinSum ds) <= 2 * g`.
3. **`lem_model_adjacent_uniqueness`** (`[propext, Quot.sound]`) — Proves **Lemma `lem:model:adjacent`** for ALL even `H = 2k`: odd-prefix sum recovery, head even-suffix recovery `p_0 = S - sum_{j even} a_j`, and global uniqueness (`sumI ps = sumI qs` & `adjSums ps = adjSums qs` -> `ps = qs`).
4. **`blotto_adjacent_stability_and_tie_share_cert`** (`[propext]`-only via `rfl`) — Certifies exact equality between the `eq:model:share` polynomial integral and combinatorial tie-sharing for `4` players (`3` opponents, exact common-denominator value `148 / 1440 = 37 / 360`), plus sharpness witness `[0, 3, 0, 2, 0]` and strict-sharpening witness `[1, 2, 1, 0]`.

## 2. Exact Zero-Float Verification (`src/verify_colonel_blotto_lemmas.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: bd76f6d53d1bf9bc`, `OVERALL: ALL PASS`, `0.22s`):
- Verifies `lem:model:adjacent` inversion and `L^1` stability on `20` even-$H$ cases (`H = 2..10`) plus `5` sharp perturbations attaining `|p'_1 - p_1| = ||a' - a||_1`.
- Verifies our exact `lem:model:deficits` identity and strict sharpening across `48` strategy profiles of a concrete `4x4` zero-sum game (`beta = 1/4`).
- Verifies `eq:model:share` symbolically vs. direct tie-subset summation for `n = 2, 3, 4` players and executes exact pure-`Q` RREF support reduction (`lem:model:support`) from `10` allocations down to `7 <= m*B = 9` for `(m, B) = (3, 3)` with identical battlefield bid marginals.
