# Radar Sweep #148 — Ordered List Coloring (`arXiv:2611.41689`)

- **Date:** 2026-12-01
- **Paper:** Paweł Rafał Bieliński, Michał Dębski, Marta Piecyk, Paweł Rzążewski, & Jakub Żuchowski, *"List coloring in hereditary classes of ordered graphs, revisited"* (`arXiv:2611.41689`)
- **Contribution:** `contributions/2026-12-01_ordered_list_coloring_fork_tw_o_kqr2_and_abba_sharp/` (Contrib #153, `OPP-2026-12-01-171`)
- **Key Verified Improvements:**
  1. **Single-Sweep Merge-Tree Collapse of `Lemma lem:fork-tw`:** Slashes $\operatorname{tw}(F)$ from $O(kqr^3)$ to $w_{\mathrm{new}} = (q-1) + (r-1)^2(k-1)q + (r-1)(2kq - 2k + 1) = O(kqr^2)$ (strictly tighter for all $k\ge 1, q\ge 2, r\ge 2$; `Theorem 1.1` $O(kq^4) \to O(kq^3)$) and achieves a full $O(r^2)$-factor collapse at $k=1$ to $2qr - q - r$ (`23.45×` at $q=r=10$; `95.97×` at $q=r=20$), verified live on 30 $(k)\text{-}\mathsf{jj}$-free graphs (`63` merges, explicit TD check).
  2. **Optimal `lem:crossingXY` & `lem:branching` Constants:** Tight matching bound $q = 3k+1$ (slashing $5k+1$ via min-$B$ middle-window selection; `5,065` exhaustive perms), $\epsilon = \frac{1}{10k+2}$ (`1.40×–2.00×`), Color-Hit Pigeonhole ($\frac{1}{2}, \frac{2}{3}$ vs $\frac{1}{4}$), and exact proper-coloring counts (`6` vs `9`, `12` vs `27`), yielding **`4.20×–6.00×`** (`abab_k`) and **`4.50×`** (`aabb`) branching decay-rate gains.
  3. **`Theorem thm:abba-algorithms` Repair & Pareto-Optimality:** Repairs line 70 recurrence to $T(s) \le T(s-2) + 2T(s - \frac{1}{2}s^{1/3}) + P(s)$ via List-Drop Minimax $\delta_{(2)} \ge \lceil d/2 \rceil$, exact $\frac{2}{17}$ list balance, and unique optimum $(\alpha,\beta)=(1/3,2/3)$.
  4. **`Theorem thm:aabb-algorithms` Part 1 Tightness:** Explicit 7-vertex 3-colorable $\mathsf{aabb}$-free witness forcing 5 greedy colors (0-axiom Lean 4 kernel cert).
- **Verification:** `verify_ordered_list_coloring_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `ae2eb2ca596f3dad5b85541c4f99f831293590436cccf8264912631c57c35541`) + `OrderedListColoringSharp.lean` (`9/9` thms, `2/9` 0-axiom, `0 Classical.choice`, `2.26s`).
