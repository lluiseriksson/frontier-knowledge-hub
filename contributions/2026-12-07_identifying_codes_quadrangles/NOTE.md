# Cycle 1422 — Identifying Codes in Generalized Quadrangles

- **arXiv ID**: `2612.06483` (`math.CO`)
- **Author**: Ákos Beke
- **Title**: *New results on identifying codes in generalized quadrangles*

## Key Mathematical Structure
1. **Separating & Identifying Codes (`\gamma^{ID}(G)`)**: In a twin-free graph `G`, `C \subseteq V` is an identifying code iff it dominates (`N[v] \cap C \neq \emptyset`) and separates (`N[v] \cap C \neq N[u] \cap C` for `u \neq v`).
2. **Parametric Binomial Lower Bound (`prop:GeneralLowerBoundIdCodes`)**: Double counting `\{(v, w) : v \in C, w \in N[v]\}` in any twin-free graph of maximum degree `k` with identifying code of size `c = |C|` gives, for every integer `m \ge 1`:
   `m|V| - \sum_{i=1}^{m-1} (m - i) \binom{c}{i} \le c(k + 1)`.
3. **Recovery of Gravier et al. (`prop:GravierLowerBoundIdCode`)**: Setting `m = 3` specializes immediately to `3|V| - 2c - \binom{c}{2} \le c(k + 1)`, i.e. `6|V| \le c^2 + (2k + 5)c`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (exact combinatorial verification of `m`-parameter bounds + small twin-free witness graph checking `a_i <= binom(c, i)`, zero float): [verify_identifying_codes_quadrangles.py](verify_identifying_codes_quadrangles.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [IdentifyingCodesQuadrangles.lean](lean/IdentifyingCodesQuadrangles.lean)
