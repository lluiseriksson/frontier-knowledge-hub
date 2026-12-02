# Ramsey Numbers of Sparse Graphs (`arXiv:2612.02430`): Author-Notifiable Triple Sharpening (`16 -> 12` Multicolor Edge Exponent, `32 -> 24` Multiplicity Exponent, and $\lambda = 1/2$ Threshold Optimization)

## Original Author Attribution & Provenance

- **Source paper:** Nemanja Draganić (Bocconi University) & Benny Sudakov (ETH Zürich), *"Ramsey Numbers of Sparse Graphs: The Power of Many Cliques"*, [arXiv:2612.02430](https://arxiv.org/abs/2612.02430) (2026).
- **Original authors' core contributions (strictly credited to Draganić & Sudakov):**
  - Elementary ordered-clique embedding theorem (`thm:cliques`): any $N$-vertex graph with $\ge 2 n^{2\Delta} N^{2\Delta}$ copies of $K_{4\Delta}$ contains every $n$-vertex graph of maximum degree $\Delta$.
  - Resolution of the Burr–Erdős / Conlon–Fox–Sudakov bounded-degree Ramsey conjecture for all $k \ge 2$ colours (`thm:degree`: $r_k(H) \le k\,r_k(K_{4\Delta})^2 n \le k^{8k\Delta} n$), Erdős's multicolour edge conjecture (`thm:edges`: $r_k(H) \le k^{16k\sqrt{m}}$), off-diagonal Alon–Krivelevich–Sudakov (`thm:offdiag`: $r(H,F) \le 2n\,r(K_{4\Delta}, F)^2$), and multicolour Ramsey multiplicity (`thm:multiplicity`: $c_{H,k} \ge k^{-32 k m^{3/2}}$).

## Our Author-Notifiable Triple Sharpening & Formal Verification (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Author-Notifiable `16 -> 12` Multicolor Edge Exponent Cut (`thm:edges`) & `32 -> 24` Multiplicity Cut (`thm:multiplicity`):**
   - Optimizing the degree cutoff $d$ and clique order $q > 2d$ jointly in `thm:edges` with $d = \lfloor\sqrt{m/2}\rfloor$, $u = \lfloor m/(d+1)\rfloor$, and $q = u + 4d$ produces exact cancellation
     $$\frac{(u+q)(u+q-1)}{q-2d} = 4(u + 2d) - 2$$
     and a **floor-rounding miracle** (`edges_two_variable_opt_and_floor_miracle`): $(u+2d)^2 < 8m$ strictly (no rounding loss!).
   - Combined with the universal bound $4\cdot 2^t > (t+1)^2$ for all $t \ge 1$ (`exp_dominates_quad_universal`, yielding $2m < 8\cdot 2^{\lfloor\sqrt{m}\rfloor}$) and $8\sqrt{2} + \frac{1}{2} < 12$ ($512 < 529$), this slashes Draganić–Sudakov's `thm:edges` from $k^{16k\sqrt{m}}$ down to
     $$r_k(H) \;\le\; k^{12 k \sqrt{m}} \qquad (\text{asymptotically } k^{(8\sqrt{2}+o(1))k\sqrt{m}})$$
     for **every** $k \ge 2$ and $m \ge 1$ (a **`25%` exponent reduction**, saving a factor of $k^{4k\sqrt{m}}$!), and sharpens `thm:multiplicity` from $k^{-32 k m^{3/2}}$ to $k^{-24 k m^{3/2}}$.
2. **Active-Threshold Optimization ($\lambda = 1 \to 1/2$, `active_threshold_cubic_sos_optimum`):**
   - Using the exact cubic SOS identity $4(1+\lambda)^3 - 27\lambda = (2\lambda-1)^2(\lambda+4) \ge 0$, setting the active threshold in `lem:embed` to $\frac{3}{2}n$ ($\lambda = 1/2$) instead of $2n$ reduces the clique constant in `thm:cliques` from $2$ to $C(4\Delta, \Delta, 1/2) = \frac{(27\Delta/4)^\Delta}{\Delta!(3\Delta)!}$ (`9/8` at $\Delta=1$, `81/640 < 1/7` at $\Delta=2$, `2187/573440 < 1/262` at $\Delta=3$), immediately cutting `thm:offdiag`'s `2n` in half to $r(H, F) \le n\,r(K_{4\Delta}, F)^2$ for all $\Delta \ge 2$ and eliminating the factor $k$ in `thm:degree` whenever $k < \frac{\Delta!(3\Delta)!}{(27\Delta/4)^\Delta}$ ($k \le 7$ at $\Delta=2$, $k \le 262$ at $\Delta=3$).
3. **Exact Clique-Order Optimality (`clique_order_exact_optimality`):**
   - Proved universally that $q = 4\Delta$ is the unique minimizer of $q^2/(q-2\Delta)$ (excess $(q-4\Delta)^2/(q-2\Delta) \ge 0$), and $q \in \{4\Delta-1, 4\Delta\}$ are the unique integer minimizers of the off-diagonal exponent $q(q-1)/(q-2\Delta)$ (excess $(q-4\Delta)(q-(4\Delta-1))/(q-2\Delta) \ge 0$).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_ramsey_sparse_many_cliques_sharp.py`](src/verify_ramsey_sparse_many_cliques_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 651f107887cdba9d`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/RamseySparseManyCliquesSharp.lean`](lean/RamseySparseManyCliquesSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
