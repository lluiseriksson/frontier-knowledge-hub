# Graham's Rearrangement Conjecture in Finite Groups (`arXiv:2612.02209`): Universal Algebraic/Probabilistic Core & Exhaustive Non-Abelian Group Certification

## Original Author Attribution & Provenance

- **Source paper:** Peiru Kuang & Yan Wang (School of Mathematical Sciences, Shanghai Jiao Tong University), *"Graham's rearrangement conjecture in finite groups"*, [arXiv:2612.02209](https://arxiv.org/abs/2612.02209) (2026).
- **Original authors' core contributions (strictly credited to Kuang & Wang):**
  - Proof of Graham's rearrangement conjecture for all sufficiently large subsets ($|S| \ge n_0$) of arbitrary finite groups (Theorem `thm:main`) and the equivalent rainbow directed path theorem in Cayley digraphs (Corollary `cor:rainbow-path`).
  - Extension of the additive-dimension criterion to abelian quotients (Theorem `thm:quotient-dimension`), random-walk return-probability control, and the Euclidean isometry local model for slow-growth Cayley digraphs.

## Our Formally Verified Algebraic/Probabilistic Core & Exact Audits (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Group-Theoretic & Probabilistic Lemmas (`GrahamRearrangementFiniteGroupsSharp.lean`):**
   - `interval_product_and_left_translation_equiv`: universal Lean proof over arbitrary abstract groups (`GroupOps G`) that partial-product collisions correspond iff an interval product equals $1$, left translation preserves rainbow paths, and translate equations $gu = p$ have the unique solution $g = pu^{-1}$.
   - `falling_factorial_exposure_bounds` & `weierstrass_lll_product_bound`: universal proofs of Lemma `lem:ordered-color-exposure`(i) falling-factorial monotonicity ($(N)_k \le N^k$ and $(N-d)_k \le (N)_k$) and the cleared Weierstrass/Lovász Local Lemma product inequality $\prod(1 - a_i/D) \ge 1 - \sum a_i/D$ underlying `eq:permutation-lll`, plus `lazy_walk_measure_lower_bound` ($\theta \ge \mu/4$).
2. **Exhaustive Non-Abelian Finite-Group & Collision-Expectation Audits (`verify_graham_rearrangement_finite_groups_sharp.py`):**
   - Exhaustively certified Graham's rearrangement conjecture on **100% (`285/285`)** of nonempty subsets $S \subseteq G \setminus \{1\}$ of $S_3$ (`31/31`), $D_4$ (`127/127`), and $Q_8$ (`127/127`), plus a full-size ($n=11$) valid ordering in $A_4$.
   - Independently verified exact Cayley translate double-counting $\sum_{g \in G} |P \cap gQ| = |P||Q|$, exact random-walk return probability monotonicity $p_t = \theta^{*t}(1) \ge 1/|G|$, and exact Lemma `lem:ordered-color-exposure`(iii) collision expectation $\mathbb{E}\|\lambda_{j,U}\|_2^2 \le \binom{u}{j}^{-1} + (N - \min(u, 2j) + 1)^{-1}$ on $D_4$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_graham_rearrangement_finite_groups_sharp.py`](src/verify_graham_rearrangement_finite_groups_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 8c53fc21d5a11fbb`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/GrahamRearrangementFiniteGroupsSharp.lean`](lean/GrahamRearrangementFiniteGroupsSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
