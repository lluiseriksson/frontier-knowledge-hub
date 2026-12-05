# Cycle #541 — Boolean Basis and Succinctness of Modal Logic and Computation Tree Logic via Hella–Vilander Games

- **arXiv:** [`2611.41525`](https://arxiv.org/abs/2611.41525) ([cs.LO])
- **Author:** Sebastian Pfau (Technische Universität Ilmenau)
- **Domain:** Modal & Temporal Logic / Proof Complexity / Model Comparison Games
- **Slug:** `boolean_basis_succinctness_ml_ctl`

## Paper Summary & Audit Notes

Pfau introduces the $\mathcal{M}$-Operator-Number ($\mathcal{M}$-ON) model comparison game—modifying Hella–Vilander and Vinall-Smeeth's $l$-QVT tidied unordered-pair game—to count modal operators ($\Diamond, \Box$) in `ML` and temporal operators ($EX, EG, EF, EU, AX, AG, AF, AU$) in `CTL` separately from formula size:

1. **Game Characterization (`Thm. 6`, `Thm. 17`):** Player $S$ (Samson) has a winning strategy from $(t(\{A,B\}), k)$ iff there exists an `ML` (resp. `CTL`) formula $\varphi$ separating $(\mathcal{M}, A)$ from $(\mathcal{M}, B)$ with operator-number $|\varphi|_O \le k$.
2. **Upper Bounds (`Lem. 8`, Spira Decomposition):** Naive $\varphi \leftrightarrow \psi \mapsto (\varphi \land \psi) \lor (\neg \varphi \land \neg \psi)$ keeps size blowup $\le 2^{|\varphi|}$ while allowing operator-number blowup if an operator sits under nested $\leftrightarrow$; Spira's operator-pivoting construction avoids nested operator-scope bi-implications and bounds $|\text{elim}(\varphi)|_O \le 2^{|\varphi|_O} \cdot |\varphi|_O$.
3. **Exponential Gaps on Framed Kripke Classes (`Sec. 4–5`):**
- **Transitive & Reflexive (`Thm. 11`, $\mathcal{M}_{t,r}$):** Layer indicators $\chi_i = \chi_i^+ \land \neg \chi_{i+1}^+$ force single-layer transitions and separate $(\mathcal{M}_{t,r}, a_n)$ from $(\mathcal{M}_{t,r}, b_n)$ in `ML[↔]` using $12n^2 + 2n$ operators and size $36n^2 + 21n + 1$ (note line 429 states $24n^2 + 10n$ and $36n^2 + 17n + 1$, omitting the $1/2$ in $\sum_{k=1}^n 24k$), whereas every `ML` separator requires $> 2^n - 2$ modal operators. Gap extends to `DAG(ML)`, all frames, transitive, reflexive, serial, and weakly dense classes.
   - **Symmetric & Reflexive (`Thm. 14`, $\mathcal{M}_{s,r}$):** Even simpler alternating layer colors $\{q_0, q_1, q_2\}$ yield linear `ML[↔]` separators ($g_1(n) = 4n$, $g_2(n) = 15n + 1$) while Duplicator maintains a `W_D^0..W_D^8` invariant for budget $2^n - 2$.
   - **Transitive & Symmetric Collapse (`Thm. 16`):** Any connected transitive + symmetric Kripke frame is either in $\mathcal{S}_{S5}$ (verified polynomial translation) or a single edgeless node ($\Diamond \top$ discriminates them), so $(\psi_1 \land \Diamond \top) \lor (\psi_2 \land \Box \bot)$ eliminates the exponential gap.
   - **Serial & Transitive `CTL` Gap (`Thm. 21`, $\mathcal{M}_c$):** Adding sink $c$ restores seriality (`EU`/`AU` normalization P1–P3 + `Lem. 20` split optimality) and proves both `ML[↔]` and `DAG(CTL)` can be exponentially more operator-succinct and size-succinct than `CTL`, despite `CTL` being strictly more expressive than `ML[↔]`.

### Audit Observations & Minor Paper Typos Found
Our full 1,446-line audit verified all core lower-bound invariants (`W_D^0..W_D^8` transition closure, P1–P3 `EU`/`AU` parameter halving budgets, Spira step bound) and cataloged several minor typographical slips in the manuscript (none affecting soundness):
- **Lines 427–429 (`Lem. 9`, $\chi_i^+$ self-loop off-by-one & indexing bug):** Two subtle errors combine in the paper's definition $\chi_0^+ := \top$, $\chi_{i+1}^+ := \Diamond(q_{i \bmod 3} \land \chi_i^+)$:
  1. Because layer $0$ ($a_0, b_0$) has a self-loop in $R_{t,r}$ AND carries label $q_0$, $\chi_1^+ = \Diamond(q_0 \land \top)$ already holds at layer $0$, making $\chi_0 = \chi_0^+ \land \neg \chi_1^+$ identically false on layer $0$ and shifting $\chi_i$ down by $1$ layer.
  2. Layer labels alternate downward ($3i \mapsto q_0$, $3i-1 \mapsto q_1$, $3i-2 \mapsto q_2$), i.e., $q_{(-k)\bmod 3}$ going upward, not ascending $q_{i \bmod 3}$.
  Replacing the step index with $q_{(-i)\bmod 3}$ for $i \ge 1$ ($\chi_1^+ = \Diamond(q_2 \land \top)$) restores exact layer characterization $\chi_i^+ \iff \text{layer} \ge i$ and $\chi_i \iff \text{layer} = i$ on $\mathcal{M}_{t,r}$. Conversely, Lemma 18 claims $\mathcal{M}_c$ (where $W$ has no self-loops, only sink $c$ self-loops) reuses the exact same $\psi_i$ verbatim; because $\mathcal{M}_c$ is irreflexive on $W$, $\chi_i^+$ on $\mathcal{M}_c$ requires the shifted descending step $q_{(-(i-1))\bmod 3}$ instead.
- **Line 429 (`Lem. 9` & `Lem. 18`, dead-end $8_i$ bug for $i \ge 2$):** In $\mathcal{M}$, nodes $8_i$ ($i \ge 2$) at layer $3(i-1)$ have **no** outgoing base edges; adding only self-loops and $\ge 2$-layer jumps leaves $8_i$ with no edge to layer $3(i-1)-1$ ($1_{i-1}, 2_{i-1}, 3_{i-1}$). Consequently $8_i$ fails $\chi_{3(i-1)}$ in both $\mathcal{M}_{t,r}$ and $\mathcal{M}_c$, making $\Diamond(p_1 \land \chi_{3(i-1)})$ identically false across segment $i \ge 2$ and breaking separation! Our model checker caught this failure at $i=2$ and confirms full separation once $p_1 \land \chi_{3(i-1)}$ is replaced by $p_1$ ($i=1$) / $p_1 \land \chi_{3(i-1)-2}^+$ ($i \ge 2$), which isolates $8_i$ among all $p_1$-nodes reachable from layer $3i-2$.
- Line 450 (`Sec. 4.1`): `({1},{2})` written instead of `({1},{3})` when pairing successors `6` and `7`.
- Lines 442 / 853: `V_c(4_i) = V_c(5_i) = {q_0}` misprint for `{q_2}`.
- Lines 1056 / 1071 / 1085 / 1149 (`M_c` game): `(5_i, b_i)` / `(1_i, b_i)` dropped `-1` on `b_{i-1}`; similarly lines 1118 and 1269 have `{1,5}` / `{3,6}` table typos for `{1,b}` / `{5,6}`.
- In Section 5 `CTL` `AU`-move on `4,7`, `(2,4);(7,b)` vs `(3,b);(6,a)` preserves Duplicator invariants identically when index `-1` is restored.

## Verification Artifacts

- [`BooleanBasisSuccinctnessMlCtl.lean`](BooleanBasisSuccinctnessMlCtl.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited cleanly: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_boolean_basis_succinctness_ml_ctl.py`](verify_boolean_basis_succinctness_ml_ctl.py): Pure-stdlib exact Kripke model checker + `M-ON` game closure verifier (`python3 -W error`), deterministic SHA-256 certificate.
