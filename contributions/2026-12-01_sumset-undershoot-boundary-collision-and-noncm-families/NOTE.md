# Boundary Collision Laws, Universal One-Hole Removal ($\tau = 2$), Cubic Strict-Undershoot Families, and an Infinite 5-Element Non-Overshooting Non-CM Family for $h$-Fold Sumsets

- **Contribution ID:** `#59` (Sweep `#51` / `OPP-2026-12-01-67`)
- **Date:** 2026-12-01
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (this note); MIT (code and Lean 4 formalization)
- **Target Frontier Literature:**
  - P. Chaudhary & K. Khandelwal, *Undershoot of $h$-fold sumsets: Apéry spectra, similar ordering and the three-distance theorem*, `arXiv:2611.33046v1` (2026), **§8 Open Problem 3** (*"Which non-Cohen–Macaulay sets with five or more elements overshoot their mass?"*) and Proposition 5.2.
  - Complementing `LuminaBench/solved-conjectures` (which addressed Open Problem 2 for 4-element sets $\{0, a, b, kb\}$).

---

## 1. Executive Summary

For a finite set $A_0 \subset \mathbb{N}$ with $\min A_0 = 0$, $\max A_0 = d$, and $\gcd(A_0) = 1$, let $S_1 = \langle A_0 \rangle$ and $S_2 = \langle d - A_0 \rangle$ be its left and right numerical semigroups, with conductors $c_1, c_2$, gap-run triangular weights $\mathcal{M}(S_i) = \sum_r \binom{\ell_r + 1}{2}$, total mass $\mathcal{M} = \mathcal{M}(S_1) + \mathcal{M}(S_2)$, ideal sumset $I_h = \{n \in [0, hd] : n \in S_1 \text{ and } hd - n \in S_2\}$, failing set $F_h = I_h \setminus hA_0$, and stabilization threshold $\tau(A_0) = \max\{h : F_h \neq \emptyset\} + 1$ (with $\tau = 0$ iff $A_0$ is Cohen–Macaulay). A set **overshoots** if $\mathrm{Tot}(hA_0) > \mathcal{M}$ for some $h \ge 1$.

Answering §8 Open Problem 3 of `arXiv:2611.33046v1` structurally, we establish five exact theorems — verified computationally by an AST-audited zero-float Python verifier (`SHA256-16: 84712108fd911075`) and machine-checked in zero-dependency Lean 4.36.0 (`SumsetUndershootNonCM.lean`, 7/7 headline theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`):

1. **Exact Boundary Collision Laws (universal over all finite $A_0 \subset \mathbb{N}$ with $c_1, c_2 > 0$):**
   Let $L_1, L_2 \ge 1$ be the terminal gap-run lengths of $S_1, S_2$ ending at $c_1 - 1, c_2 - 1$.
   - At $hd = c_1 + c_2 - 1$:
     $$\mathrm{Tot}(I_h) - \mathcal{M} = L_1 L_2 \ge 1.$$
     *Consequences:* (i) Sharpens Proposition 5.2 of `arXiv:2611.33046v1`: every non-CM set with $c_1, c_2 > 0$ and $(\tau - 1)d \ge c_1 + c_2 - 1$ **must overshoot**, proving the threshold $(\tau - 1)d \le c_1 + c_2 - 2$ is sharp; (ii) **Universal CM Overshoot Trigger:** every set $A_0$ (even Cohen–Macaulay!) with $c_1, c_2 > 0$ and $d \mid (c_1 + c_2 - 1)$ strictly overshoots at $h = (c_1 + c_2 - 1)/d$ by $L_1 L_2 \ge 1$. (Minimal CM overshoot witness: $\{0, 2, 8, 11\}$, $\tau = 0$, $\mathrm{Tot}(A_0) = 19 > 18 = \mathcal{M}$.)
   - At $hd = c_1 + c_2 - 2$:
     $$\mathrm{Tot}(I_h) - \mathcal{M} = (L_1 - 1)(L_2 - 1) - 1.$$
     At any failing level with $hd = c_1 + c_2 - 2$, non-overshoot holds **if and only if** $(L_1 = 1 \lor L_2 = 1)$ **and** $F_h = \{z\}$ is a single isolated missing sum ($z - 1, z + 1 \in hA_0$), yielding exact equality $\mathrm{Tot}(hA_0) = \mathcal{M}$.
   - At $hd = c_1 + c_2 - 3$ with $L_1 = L_2 = 1$ and preceding gap runs of lengths $L_1', L_2' \ge 0$:
     $$\mathrm{Tot}(I_h) - \mathcal{M} = (L_1' + 1)(L_2' + 1) + L_1' + L_2' \ge 1.$$

2. **Universal One-Hole Removal Theorem ($\tau = 2$):**
   For arbitrary predicates $A \subseteq B \subseteq A \cup \{x\}$ on $\mathbb{N}$, if $x + B \subseteq 2A$, then $hA = hB$ for **all** $h \ge 2$. In particular, whenever $B$ is a Cohen–Macaulay set ($B = I_1(B)$) with $x \in B \setminus \{0, d\}$ satisfying $x \in S_1(A)$, $d - x \in S_2(A)$, and $x + B \subseteq 2A$, the punctured set $A = B \setminus \{x\}$ is non-CM with $\tau(A) = 2$, $F_1(A) = \{x\}$, and $hA = hB = I_h(A)$ for all $h \ge 2$.

3. **Infinite Fixed-Size-8 Symmetric Non-CM Family with Unbounded Cubic Strict Deficit $\Theta(k^3) \to \infty$:**
   For every integer $k \ge 3$, define the symmetric 8-element set
   $$A_k^{\text{strict}} := \{0, k, k+1, 2k, 2k+2, 3k+1, 3k+2, 4k+2\} = \bigl(2\{0, k, k+1, 2k+1\}\bigr) \setminus \{2k+1\}.$$
   Then $S_1 = S_2 = \langle k, k+1 \rangle$, $c_1 = c_2 = k(k-1)$, $\mathcal{M} = 2\binom{k+1}{3} = \frac{(k-1)k(k+1)}{3}$, all 9 sums $(2k+1) + B_k \subseteq 2 A_k^{\text{strict}}$ hold identically, $\tau(A_k^{\text{strict}}) = 2$, $F_1 = \{2k+1\}$, and $\mathrm{Tot}(h A_k^{\text{strict}}) = \mathrm{Tot}(h B_k) = 2\binom{k+1}{3} - 2\binom{\max(0, k+1-2h)}{3} \le \mathcal{M}$ for all $h \ge 2$. At $h = 1$:
   $$\mathrm{Tot}(A_k^{\text{strict}}) = 2k^2 - 4k + 3, \qquad \mathcal{M} - \mathrm{Tot}(A_k^{\text{strict}}) = \frac{k^3 - 6k^2 + 11k - 9}{3} = \frac{(k-4)^3 + 6(k-4)^2 + 11(k-4) + 3}{3}.$$
   - Sharp phase transition: $k = 3$ overshoots by $+1$ ($\mathrm{Tot} = 9 > 8 = \mathcal{M}$), while for **all** $k \ge 4$, $A_k^{\text{strict}}$ is a fixed-size-8 non-CM set that **never overshoots** and **strictly undershoots at its unique failing level by $\Theta(k^3) \to \infty$** (e.g., deficit $1$ at $k = 4$, $571$ at $k = 14$).

4. **Infinite 5-Element Non-Overshooting Non-CM Family Generalizing Bermejo–Gimenez `{0, 5, 9, 11, 20}`:**
   For $m \ge 3$, define $A_m := \{0, m, 2m-1, 2m+1, 4m\}$:
   - $m = 3$ ($\{0, 3, 5, 7, 12\}$) is non-CM ($\tau = 4$) and overshoots;
   - Even $m = 2r \ge 4$ are **Cohen–Macaulay** ($\tau = 0$, verified for $m \in \{4, 6, 8, 10, 12, 14\}$);
   - Odd $m = 2r + 1 \ge 5$ ($r \ge 2$) are **non-CM** with exact conductors $c_1(r) = 4r^2 + r$, $c_2(r) = 4r^2 + 11r + 6$, exact isolated terminal gaps $L_1 = L_2 = 1$ (proved unconditionally for all $r \ge 2$: $c_1 - 1 \notin S_1$, $c_1 - 2 \in S_1$, $c_2 - 1 \notin S_2$, $c_2 - 2 \in S_2$), exact cubic mass $3\mathcal{M}(r) = r(8r^2 + 30r + 19)$, exact boundary collision $(r+1)(8r+4) = c_1(r) + c_2(r) - 2$, and exact isolated missing sum $z_r = 4r^2 + 3r + 2 \in I_{r+1} \setminus (r+1)A_{2r+1}$ with $z_r \pm 1 \in (r+1)A_{2r+1}$ (proved unconditionally for all $r \ge 2$!). Hence every $A_{2r+1}$ ($r \ge 2$) attains $\mathrm{Tot}((r+1)A_{2r+1}) = \mathcal{M}(r)$ at its failing level and achieves **zero overshoot** (verified exhaustively for $r = 2, \dots, 7$).

5. **Exhaustive Minimal-Diameter Classifications ($|A_0| = 5$ and $|A_0| = 6$):**
   - For 5-element sets: **zero** non-overshooting non-CM sets exist for $d \le 19$; at the sharp minimum diameter $d_{\min} = 20$, there are **exactly 4** such sets — $\{0, 5, 9, 11, 20\}$ (Bermejo–Gimenez, $r = 2$ in our family), $\{0, 3, 9, 11, 20\}$, and their reflections $\{0, 9, 11, 15, 20\}$, $\{0, 9, 11, 17, 20\}$ — all attaining exact boundary equality $3 \cdot 20 = c_1 + c_2 - 2$ with $F_3 = \{24\}$. Across all $d \le 24$, there are **11** non-overshooting non-CM 5-sets and **0** strictly undershooting 5-sets.
   - For 6-element sets: strictly undershooting non-CM sets appear already at $d = 16$ (4 sets: $\{0, 4, 5, 9, 12, 16\}$ and $\{0, 4, 7, 11, 12, 16\}$ with deficit $3$; $\{0, 3, 4, 7, 12, 16\}$ and $\{0, 4, 9, 12, 13, 16\}$ with deficit $2$, all with $\tau = 2$ and $F_1 = \{8\}$).

---

## 2. Honest Scope & Limitations

- **What is proved unconditionally for all parameters in Lean 4 (`SumsetUndershootNonCM.lean`):**
  1. All four triangular gap-merge collision laws (`boundary_collision_minus_one_and_two`).
  2. The abstract One-Hole Removal stabilization theorem `hFold A h n ↔ hFold B h n` for all $h \ge 2$ (`one_hole_removal_stabilizes_at_two`).
  3. Complete 9-sum absorption, $\tau = 2$ stabilization, exact mass, exact $\mathrm{Tot}(A_k^{\text{strict}})$, sharp $k = 3 \to 4$ phase transition, and unbounded cubic deficit $\frac{k^3-6k^2+11k-9}{3} > 0$ for all $k \ge 4$ (`strict_family_nine_sum_inclusion_all_k`, `strict_family_exact_tot_and_cubic_deficit_all_k`).
  4. For the 5-element family $A_{2r+1}$ ($r \ge 2$): $z_r \in I_{r+1} \setminus (r+1)A_{2r+1}$, $z_r \pm 1 \in (r+1)A_{2r+1}$, exact boundary equation $(r+1)d = c_1 + c_2 - 2$, exact non-membership $c_1 - 1 \notin S_1, c_2 - 1 \notin S_2$ and membership $c_1 - 2 \in S_1, c_2 - 2 \in S_2$ ($L_1 = L_2 = 1$), and exact cubic mass identity (`five_element_family_missing_sum_all_r`, `five_element_family_boundary_and_mass_all_r`).
  5. Exact kernel-reduced decidable certificates for `{0,2,8,11}`, `{0,5,9,11,20}`, `{0,3,9,11,20}`, and `{0,4,5,9,12,16}` (`minimal_witnesses_decidable_certs`).
- **What is verified computationally over finite ranges (Python verifier `verify_sumset_undershoot_noncm.py`):**
  - Full verification of the boundary collision formulas across all coprime 4-sets with $d \le 22$ (14 cases at $c_1+c_2-1$, 428 cases at $c_1+c_2-2$, 10 isolated cases at $c_1+c_2-3$).
  - Full computation of $hA_k^{\text{strict}}$ and $hB_k$ (confirming $B_k$ is CM and $F_h = \emptyset$ for all $h \ge 2$) for $k = 3, \dots, 14$.
  - Full verification that $A_m$ is CM for even $m \in \{4, 6, 8, 10, 12, 14\}$ and that $A_{2r+1}$ has unique failing level $h = r+1$ with $F_{r+1} = \{z_r\}$ and zero overshoot across all $h \ge 1$ for $m \in \{5, 7, 9, 11, 13, 15\}$. (Extending the Lean formalization to prove $F_h(A_{2r+1}) = \emptyset$ for all $h \neq r+1$ and $B_k$ CM for all $k$ is a natural follow-up.)
  - Exhaustive 5-element search for all $d \le 24$ ($d_{\min} = 20$ exact 4 sets, 11 total for $d \le 24$, 0 strict) and 6-element strict-undershoot witnesses at $d = 16$.
- **Open Question Remaining:** Does there exist a 5-element non-CM set that *strictly* undershoots at its failing level without overshooting at any level ($d \ge 25$)? Our exhaustive search proves none exists for $d \le 24$, whereas at $|A_0| = 6$ they already appear at $d = 16$, and at $|A_0| = 8$ the deficit grows cubically $\Theta(k^3) \to \infty$.

---

## 3. Reproducibility & Artifacts

- **Exact Zero-Float Verifier:** [src/verify_sumset_undershoot_noncm.py](src/verify_sumset_undershoot_noncm.py)
  - Command: `python -W error src/verify_sumset_undershoot_noncm.py`
  - Result: `AST_AUDIT: float_lits=0 float_calls=0 ast_Div=0 PASS`, `SHA256-16: 84712108fd911075`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Formalization:** [lean/SumsetUndershootNonCM.lean](lean/SumsetUndershootNonCM.lean)
  - Command: `lean -DwarningAsError=true lean/SumsetUndershootNonCM.lean`
  - Result: 7/7 headline theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
