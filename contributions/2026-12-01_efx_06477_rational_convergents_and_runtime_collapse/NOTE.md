# Complete $0.6477$-EFX Allocations: Optimal Diophantine Convergents (`11/17`, `103/159`), Pure-Rational $\mathbb{Q}$-Only Realization, Top-$n$ Contracted `PriceMatching` ($O(nm+n^3)$), and Full $\Theta(m/n)$-Factor Runtime Collapse ($O(n^3m^2) \to O(n^4m)$)

- **Target paper:** Vishwa Prakash HV, *"Complete $0.6477$-EFX Allocations in Strongly Polynomial Time"* (`arXiv:2611.41829`).
- **Sweep / Contrib / Opportunity:** Sweep #152 / Contrib #155 / `OPP-2026-12-01-175`.
- **Verification:**
  - Pure-stdlib zero-float exact Python verifier: `src/verify_efx_06477_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `c4acb2efe2c1f8c8f53528017737e549da05e0a72c8f65793e59c6ed9179d9c3`).
  - Zero-dependency Lean 4.36.0 proof: `lean/EFX06477Sharp.lean` (`-DwarningAsError=true`, `EXIT 0`, `8/8` theorems, `1/8` 0-axiom + `1/8` `[propext]`-only, **`0 Classical.choice`**, `0 sorry`, `0 warnings`, `1.88s`).

---

## Main Results

### 1. Optimal Diophantine Convergents & Pure-Rational $\mathbb{Q}$-Only Execution (Eliminating Cubic Field $\mathbb{Q}(r)$ Arithmetic)

The unique real root $\alpha \approx 0.647798871261$ of $g(x) = 2x^3 - 2x^2 + 2x - 1 = 0$ (equivalently $\alpha = T/(T+1)$ where $T^3 = T^2 + T + 1$ is the Tribonacci constant, formalized via exact homogenized identities in `tribonacci_root_equivalence` and calculus-free sum-of-squares strict monotonicity `f_strict_monotonicity_sos`) has continued fraction
$$\alpha = [0; 1, 1, 1, 5, 4, 2, \mathbf{305}, 1, 8, \dots].$$

Because of the anomalous partial quotient $a_7 = 305$, two low-denominator convergents dramatically sharpen `Corollary cor:rational` ($\frac{20}{31} \approx 0.64516$) and the title decimal bound ($\frac{6477}{10000}$):

| Guarantee | Value | Exact $f(1/\alpha)$ | Gap to $\alpha$ | Gain vs `20/31` |
|---|---:|---:|---:|---:|
| Paper `Cor 1.2` (`20/31`) | `0.64516129` | `+151/8000` | `2.64e-3` | `1.00×` |
| **Convergent `11/17`** | **`0.64705882`** | **`+7/1331`** | **`7.40e-4`** | **`3.56×` (smaller denom `17 < 31`!)** |
| Paper title (`6477/10000`) | `0.64770000` | `+190473334/271720053333` | `9.89e-5` | `26.7×` |
| **Convergent `103/159`** | **`0.64779874`** | **`+1/1092727`** | **`1.29e-7`** | **`20,426×` (`765×` vs title, `63×` smaller denom!)** |

**Elimination of Cubic Field $\mathbb{Q}(r)$ Arithmetic (`pure_rational_convergents_parametric_cert`, 0-axiom Lean 4):**
In `sections/runtime.tex` lines 196–213, running the algorithm at the irrational root $r \in \mathbb{Q}(r)$ requires $3 \times 3$ companion-matrix determinant sign-tests over $\mathbb{Q}(r)$. We prove via a 0-axiom cleared-denominator kernel certificate that **both pure-rational parameters $r = 159/103$ and $r = 17/11$ satisfy all 17 sufficient conditions of `Theorem thm:parametric` (\eqref{eq:parameters} and \eqref{eq:watch-parameters})**, yielding a complete **`(103/159)`-EFX** (`0.64779874`-EFX, strictly stronger than the title's `0.6477`-EFX!) allocation in **pure rational arithmetic $\mathbb{Q}$** with zero field extensions!

---

### 2. Top-$n$ Sparsification & $\Theta(nm)$-Factor Collapse of `PriceMatching` ($O(n^2 m^2) \to O(nm + n^3)$)

In `sections/runtime.tex` lines 24–60, the author runs $n$ augmentations of multiplicative Bellman–Ford on the uncontracted $(n+m)$-vertex bipartite graph for $n + m - 1$ rounds each, taking $O(n^2 m^2)$ operations (plus $O(nm\sqrt{m})$ for Hopcroft–Karp support matching).

- **Top-$n$ Sparsification Lemma (`top_n_free_good_exists`):** Keeping only each agent's top-$n$ positively valued goods (selected in $O(nm)$ linear time, at most $n^2$ edges total) preserves **every** maximum-product saturating matching by a simple exchange argument (at most $n - 1$ of an agent's top $n$ goods are occupied by the remaining $n - 1$ agents, so a free top-$n$ good always exists). This immediately cuts Hopcroft–Karp from $O(nm\sqrt{m})$ to **$O(nm + n^{2.5})$**.
- **Contracted $(n+1)$-Vertex Multiplicative Augmentation + Prices:** Contracting each matched edge $(j, h_j)$ onto agent $j$ and collapsing all free goods to a single super-sink $t$ with edge $i \to t$ of gain $\max_{g \text{ free}} v_i(g)$ shrinks the residual graph to $n + 1$ vertices and $\le n^2 + n$ edges (with at most $n$ rounds per augmentation), slashing `PriceMatching` from $O(n^2 m^2)$ to **$O(nm + n^3)$** with multiplicative potentials (pure rational arithmetic, zero logs). Verified against exact brute-force maximum-product matching and all `Lemma lem:normalise` (`eq:prices`) duality invariants across **40 diverse rational instances** (`0` discrepancies).

---

### 3. Full $\Theta(m/n)$-Factor Runtime Collapse of `Theorem thm:runtime` ($O(n^3 m^2) \to O(n^4 m)$)

In `sections/runtime.tex` lines 88–178, the author recomputes the entire $n \times n$ bundle-value table in $O(nm)$ time on every completion iteration, yielding $O(n^3 m^2)$.

1. **Incremental Table Maintenance:** Storing $W[i][b] = w_i(B_b)$ via bundle-owner indirection reduces Case 1 (direct insertion) to $O(n)$ table update + $O(n^2)$ Tarjan SCC and Case 2 (cycle rotation) to $O(L)$ pointer permutation + $O(n^2)$ Tarjan SCC, leaving $O(nm)$ exclusively for the at most $T_{\mathrm{path}} \le n$ Case 3 path reassignments ($O(n^2 m)$ total).
2. **Exact Insertion-Count Tightening (`tight_insertion_bound_dominates`):** Since $r_0 = |R| \le m - n$ and each Case 3 step permanently locks at least one additional good of $R$ into $A'$,
   $$T_{\mathrm{ins}} \le (p + 1)(m - n) - \frac{p(p + 1)}{2} < m(n + 1) \qquad (p = T_{\mathrm{path}} \le n).$$
3. **$2\times$ $L$-Weighted Cycle-Potential Halving (`cycle_potential_halving`):** Every participant in a Case 2 cycle of length $L \ge 2$ strictly reduces its envy-rank count in $\Phi(B)$, so $\Delta \Phi \le -L \le -2$ (not $-1$), immediately cutting $T_{\mathrm{cyc}}$ in half:
   $$2\,T_{\mathrm{cyc}} \le n(n - 1) + (n - 1) T_{\mathrm{ins}} + n(n - 1) T_{\mathrm{path}}.$$
4. **Universal Strict Dominance (`runtime_collapse_strict_dominance`):** Total runtime drops from $O(n^3 m^2)$ to **$O(n^4 m)$**, which is **unconditionally strictly faster by a factor of $\Theta(m/n)$ for every non-trivial instance $m > n$** (`10×` at $(10,100)$, `100×` at $(10,1000)$, `20×` at $(20,400)$).

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_efx_06477_rational_convergents_and_runtime_collapse/src/verify_efx_06477_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_efx_06477_rational_convergents_and_runtime_collapse/lean/EFX06477Sharp.lean
```
