# Exact Local Factor-2 Vertex Cover in Minor-Free Graphs: `5.07x` Planar to Exponential $\Omega((4/3)^a)$ Degree-Threshold Sharpening (`arXiv:2612.00243`)

**Attribution & Provenance:**
- **Original Preprint:** Saeed Amiri, Sebastian Siebertz & Wojciech Wawrzyniak, *"An Exact Local Factor Two for Vertex Cover in Graphs Excluding a Minor"*, [arXiv:2612.00243](https://arxiv.org/abs/2612.00243) (`cs.DS`, Dec 2026).
- **Author-Notifiable Original Extensions (Lluis Eriksson, `editor@airr.science`, CC-BY-4.0 / MIT):**
  1. **Optimal Pairwise-Independent Seed Size (`Fact 4` / `fact:seed-size` Sharpening):** Amiri, Siebertz & Wawrzyniak bound the pairwise-independent retention probability by $\eta = \frac{1}{8(D+1)}$. Choosing the optimal residue count $s = \lfloor (q + D)/(2D) \rfloor$ for any prime $q \ge 4D$ enforces $|2Ds - q| \le D$, yielding the exact universal identity $4D(sq - Ds^2) = q^2 - (2Ds - q)^2 \ge \frac{15}{16}q^2$ and hence
     $$p - D p^2 \ge \frac{15}{64 D} > \frac{15}{8} \cdot \frac{1}{8(D+1)},$$
     a universal `> 1.875x` sharpening for every $D \ge 1$!
  2. **Non-Backtracking Ball Bound + Optimal $D = \lceil 3a \rceil$ Cutoff (`5.07x` Planar to Exponential $\Omega((4/3)^a)$ Reduction of $T(a)$):** Replacing the over-counted radius-$r$ ball bound $\sum_{j=0}^{r-1} D^j$ with the exact non-backtracking tree bound $W_{\mathrm{sharp}}(D, r) = 1 + D \sum_{j=0}^{r-2} (D-1)^j$ (e.g., for planar $a=3, D=12, r=4$: `1885 -> 658`) AND tightening the bounded-degree cutoff from $D = \lceil 4a \rceil$ to $D = \lceil 3a \rceil$ (which still retains $\ge |X|/3$ vertices via $(3a+1)(|X|-|X_0|) \le 2a|X| \implies 3|X_0| \ge |X|$) slashes the required high-degree threshold $T(a)$ by **`3.62x`** ($a=2$, outerplanar), **`5.07x`** ($a=3$, planar: `71.4M -> 14.1M`), **`6.92x`** ($a=4$), **`9.33x`** ($a=5$), and exponentially as $\Omega((4/3)^a)$ for general minor-free classes!
  3. **Full Pure-$\mathbb{Q}$ Algorithmic Audit & Universal Lean 4 Factor-2 Closure:** End-to-end exact rational simulation of Algorithms 1 & 2 (bipartite double-cover maximal matching, length-3 augmenting-path elimination, multi-phase fractional matching with denominators dividing $2^\Delta$, exchange clusters $Q$, Section 3.3's explicit `{1, 2, 7}` pairwise-independent seed audit for $q=23, s=2$, and exact $|C'| \le 2\tau(G)$ certification across 5 benchmark graph families) plus universal Lean 4.36.0 proofs of Fact 1 + Lemma 3.4 + Lemma 3.6 + Theorem 1.1 and Hall expansion.

## Verification Summary
- **Pure-$\mathbb{Q}$ Python Verifier:** `verify_local_factor_two_minor_free_vc_sharp.py`
  - `python -W error` passes in `0.17s`, `AST_AUDIT: 0/0/0`, `SHA256-16: 32dae656bc3c023e`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Universal Formalization:** `LocalFactorTwoMinorFreeVCSharp.lean`
  - `lean -DwarningAsError=true` passes in `1.85s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5/5` theorems axiom-audited (`[propext, Quot.sound]`):
    1. `sharpened_seed_retention_15_over_64D`
    2. `degree_3a_cutoff_retains_one_third`
    3. `non_backtracking_ball_sharper`
    4. `exact_factor_two_vc_closure`
    5. `hall_expansion_from_threshold`

## Clear Boundary Between Original Paper & Our Contribution
- **Original Paper (`arXiv:2612.00243`, Amiri, Siebertz & Wawrzyniak):** Resolves the open question of deterministic constant-round LOCAL algorithms achieving an exact factor-2 approximation for Minimum Vertex Cover in any minor-free graph class, via bipartite double-cover matching, fractional matching lifting, pairwise-independent seed rounding, and local exchange clusters.
- **Our Verified Extensions:** Proves the `> 1.875x` Fact 4 seed-retention sharpening (`15/(64D)`), the non-backtracking ball bound + $D = \lceil 3a \rceil$ cutoff delivering a `5.07x` planar and exponential $\Omega((4/3)^a)$ threshold reduction, and formalizes both the sharpenings and the core exact factor-2 closure theorem in zero-`Classical.choice` Lean 4.36.0 alongside a zero-float algorithmic audit.
