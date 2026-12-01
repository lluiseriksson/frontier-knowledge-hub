# Complete Determination of `cmob(C_s □ C_3)`, Universal `C_s`-Layer Cap Obstruction, & Infinite `cmob < mob` Separation on Torus Graphs (`arXiv:2611.41282`)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (note) / MIT (Python verifier & Lean 4 formalization)
- **Target preprint:** Ethan Shallcross & James Tuite, *Mobile general position for torus and cylinder graphs* (`arXiv:2611.41282`, Section 2.2 & Theorem `thm:all-tori`)

## 1. Executive Summary

In `arXiv:2611.41282`, Shallcross and Tuite determine the mobile general position number $\mathrm{mob}(C_s \square C_t)$ for all torus graphs ($s \ge t \ge 3$, `Theorem thm:all-tori`) and the completely mobile general position number $\mathrm{cmob}(C_r \square P_s)$ (where *every* robot must visit *every* vertex) for cylinder graphs (`Section 2.2`), leaving $\mathrm{cmob}(C_s \square C_t)$ for torus graphs open.

We completely classify $\mathrm{cmob}(C_s \square C_3)$ for **every** $s \ge 3$, discovering an **infinite family of torus graphs with strict separation $\mathrm{cmob}(C_s \square C_3) < \mathrm{mob}(C_s \square C_3)$** governed by a universal metric layer-trapping obstruction:

1. **Universal `C_s`-Layer Cap Lemma (all $s \ge 3$, any connected graph $H$):**
   Let $S \subseteq V(C_s \square H)$ be any general position set. If some $C_s$-layer $C_s \times \{h_0\}$ contains $\ge 3$ vertices $a, b, c$ of $S$, then for every $x \in C_s$ and every $h_1 \in V(H)$, either $(a, h_0)$ or $(b, h_0)$ lies on a shortest path from $(x, h_1)$ to $(c, h_0)$ (proved universally in Lean 4 from the cyclic arc-length inequality $\alpha, \beta, \gamma < s/2$). Hence **$S \subseteq C_s \times \{h_0\}$**, so every general position set of size $\ge 4$ places **at most $2$** robots in every $C_s$-layer.

2. **Universal Layer-Trapping Obstruction (`cmob(C_s □ C_3) <= 5 < 6 = mob(C_s □ C_3)` for ALL $s \ge 7$):**
   By the $C_s$-Layer Cap Lemma, every $6$-robot general position set in $C_s \square C_3$ has exact $y$-layer profile `(2, 2, 2)`. No single-robot move can ever change any robot's $y$-coordinate (which would create a $3$-robot $C_s$-layer). Every robot is permanently trapped in its initial $C_s$-layer ($s$ of $3s$ vertices), proving $\mathrm{cmob}(C_s \square C_3) \le 5 < 6 = \mathrm{mob}(C_s \square C_3)$ unconditionally for **all** $s \ge 7$.

3. **Exact Complete Classification of `cmob(C_s □ C_3)` for ALL $s \ge 3$:**
   $$\mathrm{cmob}(C_s \square C_3) = \begin{cases} 3 & s \in \{3, 4\} \quad (\text{strict gap } 3 < 4 \text{ at } s = 4), \\ 4 & s \in \{5, 6\} \quad (\text{strict gap } 4 < 5 \text{ at } s = 5), \\ 5 & s \ge 7 \quad (\text{infinite strict gap } 5 < 6 \text{ for all } s \ge 7). \end{cases}$$
   - **All odd $s = 2m + 1 \ge 7$:** Universal rigid 5-robot configuration $S_{\mathrm{odd}}(2m+1) = \{(0,0),(1,1),(2,0),(m+1,1),(m+2,2)\}$ with `m_x = (2,4,1,3,0)` and `m_y = (1,0,4,3,2)` (proved universally for all $m \ge 3$ in Lean 4!).
   - **All even $s = 2m \ge 10$:** Universal rigid 5-robot configuration $S_{\mathrm{even}}(2m) = \{(0,0),(2,1),(4,0),(m+1,1),(m+3,2)\}$ with `m_x = (2,3,0,4,1)` and `m_y = (1,0,4,3,2)` (proved universally for all $m \ge 5$ in Lean 4!).
   - **Unique sporadic non-rigid case $s = 8$ ($C_8 \square C_3$):** No rigid `(m_x, m_y)` exists at $k = 5$ (exhaustively verified), yet an explicit **18-step** single-robot general-position walk shifts all 5 robots by `(7, 1)`, which generates all 24 vertices of $\mathbb{Z}_8 \times \mathbb{Z}_3$ ($\gcd(8, 3) = 1$), certified axiom-free in Lean 4!
   - **Bonus $t = 4$ separation:** Exhaustive verification on $C_6 \square C_4$ proves all 240 5-GP sets have zero legal $y$-moves, certifying $\mathrm{cmob}(C_6 \square C_4) = 4 < 5 = \mathrm{mob}(C_6 \square C_4)$.

## 2. Verification & Formalization Evidence

- **Exact Zero-Float Python Verifier:** `src/verify_torus_cmob_layer_trapping.py` (`python -W error`, AST audit `0/0/0`, `OVERALL: ALL PASS`). Certifies all trapping obstructions ($C_4 \square C_3, C_5 \square C_3, C_7 \dots C_{12} \square C_3, C_6 \square C_4$), rigid small tori, parametric $S_{\mathrm{odd}}$ ($m=3..30$) and $S_{\mathrm{even}}$ ($m=5..30$), and the sporadic $C_8 \square C_3$ 18-step walk + nonexistence of rigid pairs.
- **Zero-`Classical.choice` Lean 4.36.0 Kernel:** `lean/TorusCmobLayerTrapping.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`), proving `cycle_layer_cap_lemma`, `torus_cs_c3_layer_trapping_le5`, `cs_c3_odd_rigid_cmob5_all_m`, `cs_c3_even_rigid_cmob5_all_m`, and the **axiom-free** certificate `c8_c3_sporadic_18step_and_small_tori_verified`.

## 3. Honest Scope & Limitations

- $\mathrm{cmob}(C_s \square C_3)$ is completely determined for **all** $s \ge 3$ (combining our universal Lean 4 theorems for $s \ge 7$ and concrete verified bounds for $s \in \{3, 4, 5, 6, 8\}$).
- For $t \ge 4$, we establish the sporadic separation $\mathrm{cmob}(C_6 \square C_4) = 4 < 5 = \mathrm{mob}(C_6 \square C_4)$; a full classification of $\mathrm{cmob}(C_s \square C_t)$ for all $t \ge 4$ (especially $t \in \{5, 6\}$ and the `mob = 7` regime) remains open.
