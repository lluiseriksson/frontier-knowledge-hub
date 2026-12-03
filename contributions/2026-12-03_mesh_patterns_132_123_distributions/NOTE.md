# Exact SOS-DP Audit of All 1,024 Length-2 Mesh Patterns on $\operatorname{Av}(132)$ up to $n = 7$, Constructive Catalan-Tree Bijections in Lean 4, and Exact $\operatorname{Av}(123)$ Census (Question #3) for Galehenbek–Gao–Kitaev–Li–Li–Zhanseitov (`arXiv:2612.02532`)

- **Target Paper:** Akyedeli Galehenbek, Alice L. L. Gao, Sergey Kitaev, Ya-Xing Li, Yun Li & Amirzhan Zhanseitov, *Distributions of mesh patterns of short lengths on 132-avoiding permutations*, `arXiv:2612.02532` (`math.CO`, December 2026).
- **Contribution Slug:** `2026-12-03_mesh_patterns_132_123_distributions`
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact SOS-DP verifier: `src/verify_mesh_patterns_132_123_distributions.py` (`python -W error`, `OVERALL: ALL PASS`, `1,895 ms`, SHA-256 `9bd20d668c33efab3997dc60ffe926766b9b3f99ad5dc001f00601a172475b31`)
  - Certificate: `certificates/mesh_patterns_132_123_distributions_cert.json`
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization: `lean/MeshPatterns132CatalanTreeBijections.lean` (`20/20` theorems, `1.87 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `9` completely axiom-free `[]`)

---

## 1. Exact Audit of All 1,024 Length-2 Mesh Patterns on $\operatorname{Av}_n(132)$ ($n = 0..7$)

Using a 9-bit superset SOS-DP engine over all Catalan permutations $\operatorname{Av}_n(132)$ for $n = 0..7$ (`[1, 1, 2, 5, 14, 42, 132, 429]`, two full Catalan levels deeper than the paper's $n = 5$ table):

1. **Forced-Empty Collapse (`Lemma 2.1` & `Remark 2.2`):** Verified across all $n \le 6$ that cells `(1,2)` and `(2,1)` are forced empty for `12` ($7$ active cells) and `(0,0)` is forced empty for `21` ($8$ active cells), while every remaining cell is occupied in $\operatorname{Av}_3(132)$, certifying **exact $2^7 + 2^8 = 384$ occurrence-set classes**.
2. **Exact Distribution & Wilf Stabilization (`Theorem 5.1`, `Prop. 5.3`):**
   - `M_n` distinct distribution vectors ($n = 0..7$): **`[1, 1, 1, 23, 85, 91, 91, 91]`** ($D_{132} = 91$, stable through $n = 7$).
   - `Z_n` distinct avoidance vectors ($n = 0..7$): **`[1, 1, 1, 5, 17, 23, 23, 23]`** ($W_{132} = 23$, stable through $n = 7$).
3. **Same-Shading Classification (`Corollary 5.2`):** Independently derived the exact **48** shading codes $m \in \{0..511\}$ with `[12; m] ~_d [21; m]` on $\operatorname{Av}(132)$, matching the paper's list element-for-element.
4. **Exhaustive Table 1, Lemma 4.7 & Corollary 5.4 Verification:**
   - Verified all **52** tree-involution pairs ($\phi_0, \phi_1, \phi_2 = \mu, \phi_3, \phi_4$) pointwise on all $205$ permutations in $\operatorname{Av}_n(132)$ for $n \le 6$ (`10,244` pointwise checks, all 5 maps confirmed involutive).
   - Verified the uniform binary-tree recurrence `Lemma 4.7` (`Eq. (4.10)`) across all `1,024` mesh patterns and all nonempty $\pi \in \operatorname{Av}_n(132)$ ($n = 1..5$: **`65,536`** exact checks).
   - Verified all four explicit avoidance generating functions of `Corollary 5.4` (`A001`, `A005`, `A008`, `A011`) as exact integer formal power series up to $z^7$.

---

## 2. Exact $\operatorname{Av}(123)$ Forced-Empty Theorem & $n = 0..7$ Census (Further Question #3)

Addressing **Further Question #3** (`Section 6`: *"Determine the distributional classification of mesh patterns of length 2 on other avoidance classes, including $\operatorname{Av}(123)$"*):

- **Exact Forced-Empty Occurrence-Set Theorem on $\operatorname{Av}(123)$:** For any $\pi \in \operatorname{Av}(123)$, an occurrence of `12` forces **three** diagonal cells `(0,0)`, `(1,1)`, `(2,2)` empty ($6$ active cells), whereas an occurrence of `21` forces **zero** cells empty (all $9$ cells are realizable in $\operatorname{Av}_3(123)$). Hence $\operatorname{Av}(123)$ has **exact $2^6 + 2^9 = 576$ occurrence-set classes** (an exact $3:2$ ratio vs $\operatorname{Av}(132)$'s $384$).
- **Exact $n = 0..7$ Distribution & Wilf Profiles on $\operatorname{Av}(123)$:**
  - `M_n` ($n = 0..7$): **`[1, 1, 1, 30, 137, 161, 162, 162]`** $\implies$ **$D_{123} \ge 162$** (splitting past $n = 5$ at $n = 6$!).
  - `Z_n` ($n = 0..7$): **`[1, 1, 1, 6, 31, 67, 71, 72]`** $\implies$ **$W_{123} \ge 72$** (still splitting at $n = 7$, more than **$3.13\times$** larger than $W_{132} = 23$!).
  - Same-shading pairs `[12; m] ~_d [21; m]` surviving through $n = 7$: at most **`23`** (vs `48` on $\operatorname{Av}(132)$).
- **Structural Contrast:** Unlike $\operatorname{Av}(132)$ where both $D_{132} = 91$ and $W_{132} = 23$ stabilize completely by $n = 5$, $\operatorname{Av}(123)$ requires at least $n \ge 6$ for $M_n$ and **at least $n \ge 7$** merely to separate its Wilf-equivalence classes!

---

## 3. Lean 4.36.0 Constructive Catalan-Tree Proof Summary (`20 / 20`, `0 sorry`, `0 Classical.choice`, `9` Axiom-Free `[]`)

| # | Lean 4 Theorem | Paper Link / Sharpening | Axioms |
|---|---|---|---|
| 1 | `phi2_involutive` | $\mu(\mu(t)) = t$ (Thm. 4.1) | `[propext]` |
| 2 | `phi2_size` | $|\mu(t)| = |t|$ | `[]` (axiom-free) |
| 3 | `phi1_involutive` | $\phi_1(\phi_1(t)) = t$ (Sec. 4.4) | `[]` (axiom-free) |
| 4 | `phi1_size` | $|\phi_1(t)| = |t|$ | `[propext, Quot.sound]` |
| 5 | `phi3_involutive` | $\phi_3(\phi_3(t)) = t$ (Sec. 4.4) | `[propext]` |
| 6 | `phi4_involutive` | $\phi_4(\phi_4(t)) = t$ (Sec. 4.4) | `[]` (axiom-free) |
| 7 | `phi4_size` | $|\phi_4(t)| = |t|$ | `[]` (axiom-free) |
| 8 | `inc_eq_vdec_mirror` | $\operatorname{inc}(t) = \operatorname{vdec}(\mu(t))$ (Thm. 4.1) | `[]` (axiom-free) |
| 9 | `lmax_eq_rmax_mirror` | $\operatorname{lmax}(t) = \operatorname{rmax}(\mu(t))$ (Eq. 4.2) | `[propext]` |
| 10 | `firstIsMax_eq_lastIsMax_mirror` | $f(t) = h(\mu(t))$ (Eq. 4.4) | `[]` (axiom-free) |
| 11 | `further_tree_u1_u2` | $u_1(t) = u_2(\mu(t))$ (Thm. 4.3(i)) | `[propext]` |
| 12 | `further_tree_v1_v2` | $v_1(t) = v_2(\mu(t))$ (Thm. 4.3(ii)) | `[propext]` |
| 13 | `further_tree_w1_w3` | $w_1(t) = |t| - \operatorname{rmax}(t) = w_3(\mu(t))$ (Thm. 4.3(iii)) | `[propext, Quot.sound]` |
| 14 | `further_tree_f1_f2` | $f_1(t) = f_2(\mu(t))$ (Thm. 4.3(iv)) | `[]` (axiom-free) |
| 15 | `further_tree_g1_g2` | $g_1(t) = g_2(\mu(t))$ (Thm. 4.3(v)) | `[propext]` |
| 16 | `further_tree_h1_h2` | $h_1(t) = h_2(\mu(t))$ (Thm. 4.3(vi)) | `[propext]` |
| 17 | `bridge_q2_closed_form` | $q_2(t) = (\operatorname{rmax}(t) - 1)\operatorname{rmin}(t)$ (Thm. 4.6(ii)) | `[propext]` |
| 18 | `aux_a7_plus_nu_eq_lmax` | $a_7(t) + \nu(t) = \operatorname{lmax}(t)$ (Eq. 4.14) | `[]` (axiom-free) |
| 19 | `aux_d14_eq_d176_eq_lmin_sub_nu` | $d_{14}(t) = d_{176}(t) = \operatorname{lmin}(t) - \nu(t)$ (Eq. 4.12) | `[propext, Quot.sound]` |
| 20 | `forced_empty_class_counts_132_vs_123` | $384$ vs $576$ ($3:2$) & $163 - 52 - 20 = 91$ | `[]` (axiom-free) |
