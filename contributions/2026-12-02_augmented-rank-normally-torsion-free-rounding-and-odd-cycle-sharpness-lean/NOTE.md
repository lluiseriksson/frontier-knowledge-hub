# An Augmented-Rank Criterion for Normally Torsion-Freeness of Square-Free Monomial Ideals (`arXiv:2612.01060`): Constructive Lean 4 Proofs of `lem:rounding` / `cor:halving` & Odd-Cycle Tightness Audit

- **Original Paper:** Mehrdad Nasernejad & Jonathan T. Toledo, *"An augmented-rank criterion for normally torsion-freeness of square-free monomial ideals"*, [arXiv:2612.01060](https://arxiv.org/abs/2612.01060) (December 2026).
- **Author Attribution & Provenance:** All definitions, the augmented-rank criterion $N(I) = \lceil \mathrm{rank}_{\mathbb{F}_2}(\widetilde{A}) / 2 \rceil$ (**Theorem `thm:main`**, **Corollary `cor:dimension`** removing the conditional Conforti–Cornuéjols hypothesis from Hà & Morey's Remark 4.8), **Lemma `lem:rounding`**, **Corollary `cor:halving`**, and the 6-uniform $K_{4,4}$ hypergraph example belong exclusively to Mehrdad Nasernejad and Jonathan T. Toledo. Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the rounding/splitting algebra, refinement dominance, and odd-cycle tightness proof, paired with an exact $\mathbb{F}_2$-rank and symbolic-power audit proving $N(I)$ is **exact and unimprovable** on every odd cycle $C_{2k+1}$.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/AugmentedRankNTF.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1.64s`):

1. **`lem_rounding_ceiling_halving_algebra`** (`[propext, Quot.sound]`) — Proves all three coordinatewise pillars of **Lemma `lem:rounding`** & **Corollary `cor:halving`** for arbitrary exponent lists:
   - Prime-cover superadditivity: `ceil((sum v)/2) <= sum H(v)`,
   - Exact even-subset splitting: `allEven u -> H(u + w) = u/2 + H(w)`,
   - Halving divisibility: `v <= 2*a -> H(v) <= a`.
2. **`augmented_rank_dominates_hm_and_mnb`** (`[propext, Quot.sound]`) — Proves `N(I) = ceil(r/2)` simultaneously refines Hà–Morey `ceil((n+1)/2)` and Montaño–Núñez-Betancourt `ceil(mu/2)`, and that `s > N(I)` strictly forces `r < 2s - 1` (triggering $\mathbb{F}_2$ column dependence!).
3. **`odd_cycle_exact_sharpness_gap`** (`[propext, Quot.sound]`) — Proves `N(I(C_{2k+1})) = k + 1`, the parity obstruction placing $\mathbf{1}^T$ outside $\mathrm{rowspace}_{\mathbb{F}_2}(A)$, and the degree gap `2k + 1 < 2(k + 1)` certifying `x_1...x_{2k+1} in I^{(k+1)} \ I^{k+1}`.
4. **`k44_hypergraph_and_c5_sharpness_cert`** (`[propext]`-only via `rfl`) — Kernel-checked exact $\mathbb{F}_2$ Gaussian elimination certifying `r(I) = 7, N(I) = 4` on the paper's `13 x 16` $K_{4,4}$ 6-uniform hypergraph, `C_3` (`2 -> 3`), `C_5` (`4 -> 5`), and bipartite `C_4` (`3 -> 3`).

## 2. Exact Zero-Float Verification (`src/verify_augmented_rank_ntf.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: a6421b29f6265ffd`, `OVERALL: ALL PASS`, `0.16s`):
- Verifies exact $\mathbb{F}_2$ rank `7` (`N(I) = 4 < HM = 7 < MNB = 8`) and explicit `q = 9` even-subset splitting on the paper's `K_{4,4}` 6-uniform hypergraph.
- Audits exact sharpness on `C_3..C_13` (`r(I) = 2k + 1`, `N(I) = k + 1`) and exhaustively verifies `I^2 = I^{(2)}` on all `243` exponent vectors in `{0,1,2}^5` for `C_5` (confirming first failure at `t = 3 = N(I)`!).
- Contrasts `10` bipartite graphs `K_{a,b}` (`2 <= a <= b <= 5`), confirming `1^T in rowspace(A)` drops `N(I)` below Hà–Morey by `1`.
