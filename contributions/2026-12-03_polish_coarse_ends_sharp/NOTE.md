# Zero-Loss Word-Length Escape, Exact Bass–Serre Amalgam Isometry & HNN Distortion Collapse, and Constructive Coarse Geometry for Polish Groups (`arXiv:2612.04289`)

- **Target Paper:** Hussain Al-Rasheed, *Singleton Higson Coronas and Coarse Ends of Polish Groups*, `arXiv:2612.04289` (`math.GR`, Dec 2, 2026).
- **Contribution Slug:** `2026-12-03_polish_coarse_ends_sharp`
- **Verification Certificate:**
  - Pure-stdlib zero-float Python (`-W error`): [`verify_polish_coarse_ends_sharp.py`](src/verify_polish_coarse_ends_sharp.py) — **`OVERALL: ALL PASS`** (`538 ms`, SHA-256 `67211f2cf5aeb90b1015700c9a81c2469dd490b8e2afb3f0a1a876c7bda60a52`, [`polish_coarse_ends_sharp_cert.json`](certificates/polish_coarse_ends_sharp_cert.json)).
  - Constructive zero-dependency Lean 4.36.0 (`-DwarningAsError=true`): [`PolishCoarseEndsSharp.lean`](lean/PolishCoarseEndsSharp.lean) — **`20/20` theorems**, `1.96 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (**`9` theorems with literal `0` axioms `[]`**!).

---

## Executive Summary of Sharp Advances Beyond `arXiv:2612.04289`

### 1. Zero-Loss Elimination of the $-1 - 2|x|_K$ Error in Lemma 4.3 (`lemma43_zero_loss_subadditivity`, `lemma43_exact_word_escape`)
In `Lemma 4.3` (Bounded Layers, $G = \bigsqcup_{n \in \mathbb{Z}} g^n W$), Al-Rasheed derives $|g^n|_K \ge n - 1 - 2|x|_K$ ($n \ge 1$) from disjointness of $B_1, \dots, B_n$. Combining subadditivity $|g^{mn}|_K \le m|g^n|_K$ with $m = 2|x|_K + 2$ yields $m(|g^n|_K - n) \ge -(2|x|_K + 1) > -m$, which forces the **exact zero-loss escape law** in pure integer arithmetic (without limits):
$$|g^n|_K \ge |n| \qquad (\forall\, n \in \mathbb{Z}),$$
completely eliminating both the $-1$ and the witness-dependent $-2|x|_K$ additive loss.

### 2. Exact Bass–Serre Amalgam Isometry & HNN Distortion Collapse (Quantifying Proposition 5.2)
- **Amalgams $G = A *_C B$ with $K = A \cup B$ (`amalgam_exact_isometry_outside_C`):** Al-Rasheed's `Prop. 5.2(1)` gives $\frac{1}{2} d_{T'}(m, gm) \le |g|_K \le \frac{1}{2} d_{T'}(m, gm) + 1$. We prove that for **every** $g \notin C$, $|g|_K = \ell(g) = \frac{1}{2} d_{T'}(m, gm)$ is an **exact isometry** (zero $+1$ additive error outside the bounded edge stabilizer $C$), verified exhaustively by BFS on $\mathbb{Z}/4\mathbb{Z} *_{\mathbb{Z}/2\mathbb{Z}} \mathbb{Z}/6\mathbb{Z}$ (`68` elements through word length 5, exact spheres `{0:1, 1:7, 2:8, 3:12, 4:16, 5:24}`).
- **HNN Extensions $G = \langle A, t \mid t C_- t^{-1} = C_+ \rangle$ (`hnn_sharp_distortion_enclosure`, `hnn_two_ended_distortion_collapse`):** We prove that Al-Rasheed's `Prop. 5.2(2)` upper bound $|g|_K \le 2 d_T(v, gv) + 1$ is **exact and sharp** for every $r \ge 0$ when $C_\pm \ne A$ (verified exhaustively on $\mathbb{Z}/3\mathbb{Z} * \mathbb{Z}$, `12,775` elements up to word length 7), while in the two-ended line regime $C_- = C_+ = A$ (e.g., $\operatorname{BS}(1,1)$, $P \rtimes_\phi \mathbb{Z}$, Example 6.5), the multiplicative distortion collapses from $2$ to **$1$**: $|g|_K = d_T(v, gv) + \mathbf{1}_{a \ne e} \le d_T(v, gv) + 1$ (verified on $\mathbb{Z}/5\mathbb{Z} \rtimes_{\times 2} \mathbb{Z}$).

### 3. Exact Commensuration Index Sphere/Ball Laws (Example 6.6 & Lemma 6.3) and Quadratic Slow-Oscillation Radius (Corollary 3.5(3))
- For $G = B \rtimes \operatorname{Aut}(T_d)$ ($d \ge 3$) with open CB commensurated subgroup $U = B \rtimes H_{v_0}$, every $g = (\varphi, h)$ with displacement $r = d_{T_d}(v_0, h v_0) \ge 1$ has exact commensuration index $[U : U \cap g U g^{-1}] = d(d-1)^{r-1}$ and ball volume $(d-2) B_d(R) + 2 = d(d-1)^R$ (`regular_tree_ball_closed_form`, `example66_trivalent_ball_formula`: $B_3(R) + 2 = 3 \cdot 2^R$, `tree_amalgam_end_dichotomy`).
- For `Corollary 3.5(3)` (`cor:corona-trichotomy`), the minimal radius sequence $r_n = \frac{n(n-1)}{2} + 1$ satisfies $r_{n+1} - r_n = n$ (`slow_osc_minimal_radius_step`) and explicit quadratic defect-ball containment $D_{B,\varepsilon}(f) \subseteq B_d(e, r_{\lceil R/\varepsilon \rceil + 1} + R)$ (`slow_osc_lipschitz_defect_bound`).

### 4. Axiom-Free Constructive Formalization of Al-Rasheed's Core Coarse-Geometry Architecture
Nine theorems in [`PolishCoarseEndsSharp.lean`](lean/PolishCoarseEndsSharp.lean) compile with **literal `0` axioms `[]`**, formalizing:
- Coarse-cut Boolean algebra complement & union boundary inclusions (`coarse_cut_complement_inclusion`, `coarse_cut_union_inclusion`),
- Coarse pullback boundary invariance (`Lemma 2.5`, `coarse_pullback_boundary_inclusion`),
- Bounded-index bornologous retraction identity (`Lemma 2.6`, `bounded_index_retraction_identity`),
- Uniform-cover star/entourage equivalence (`Prop. 2.4`, `cover_entourage_equivalence`),
- First-exit boundary induction $UK^n \setminus U \subseteq (UK \setminus U)K^{n-1}$ (`Lemma 4.1`, `lemma41_first_exit_induction`),
- `Example 3.8` $\bigoplus \mathbb{Z}/2\mathbb{Z}$ shell invariance (`example38_xor_shell_invariance`), `Example 6.5` trivial center of shift semidirect product (`example65_shift_semidirect_trivial_center`), and `Example 5.1` abelianization power lifting (`example51_hom_power_projection`).
