# Frontier Radar #84 — Tverberg Graphs Beyond Prime Powers (`arXiv:2611.41670`)

- **Date:** 2026-12-01
- **Source:** [`arXiv:2611.41670`](https://arxiv.org/abs/2611.41670) (*"Tverberg graphs beyond prime powers"*)
- **Contribution Built:** [`contributions/2026-12-01_tverberg-star-deficit-collapse-bipartite-and-small-q-paradox/NOTE.md`](../contributions/2026-12-01_tverberg-star-deficit-collapse-bipartite-and-small-q-paradox/NOTE.md) (**Contribution #96**, `OPP-2026-12-01-104`)
- **Domain:** Topological Combinatorics / Tverberg Theory / List-Homomorphism Complexes
- **Anti-Overlap Status:** Zero overlap with Erdős #86 (`HypercubeC4` on `pc-main`), Yang–Mills (`lenovo-ym`), or Sweeps #1–#83.

---

## Core Findings & Four Unconditional Theorems

1. **Universal Star Deficit Collapse ($\varepsilon_b^{\star}(K_{1,k}) \le 1$) & Giant Star Tverberg Theorem:**
   - Via the exact pair sequence of $(X, A)$ where $A = \bigast_{i=1}^k L_{w_i}$ and $Y_x = \bigast_{i=1}^k (L_{w_i} \setminus \{x\})$ are both $(k-2)$-connected, $\mathcal{L}_{K_{1,k}}(L)$ is $(k-2)$-connected for **every** $k \ge 1, b \ge 2$ and all lists $|L_{w_i}| \ge 2$ — collapsing `arXiv:2611.41670` Table 1's unbounded linear deficit $2k - b$ to constant $1$.
   - Yields **zero-extra-vertex** ($n = N$) Tverberg realizations of the giant star $K_{1, r-2}$ for every composite $r \ge 6$ (e.g., $r=6$: $K_{1,1}\to K_{1,4}$; $r=12$: $K_{1,2}\to K_{1,10}$; $r=30$: $K_{1,3}\to K_{1,28}$ [$9.3\times$]; $r=60$: $K_{1,3}\to K_{1,58}$ [$19.3\times$]), plus Double Giant Stars $K_{1, r-dq-2} \sqcup K_{1, r-dq-2}$ under Theorem 1.2 and prime-power $K_{1, q-1}$ with only $1$ extra vertex ($n = N + 1$ vs. $q - 2$).
2. **Exact Torsion-Free Star Betti Numbers & Exact Sharpness of Proposition 3.2:**
   - Complete exact Betti numbers of $\mathcal{L}_{K_{1,k}}([b])$ over every field $\mathbb{K}$: $\beta_{k-1}=0, \beta_k = b(b-2)^k - (b-1)^k$ for $k \le b-2$; $\beta_{k-1} = \sum_{j=0}^{b-2}(-1)^j\binom{b}{j}(b-1-j)^k$ and $\beta_k = \sum_{j=2}^{b-2}(-1)^j\binom{b}{j}(b-1-j)^k$ for $k \ge b-1$.
   - At $k = b-1$, $\beta_{b-2} = 1$ for every $b \ge 2$, proving `Proposition 3.2`'s threshold $k \le b - 2$ is **exactly sharp**, and at $k = b$, $\beta_{b-1} = b! - 1$.
3. **Complete Bipartite Bounded Deficit Outside Class $\mathscr{B}$ ($K_{a, k} \notin \mathscr{B}$):**
   - Inductive cone-attachment proves $\mathcal{L}_{K_{a,k}}(L)$ is $(k-2)$-connected whenever $|L_w| \ge a + 1$, giving $\varepsilon_b(K_{a,k}) \le a$ independent of $k$ (escaping class $\mathscr{B}$, including Figure 2(E)'s $K_{2,3}$ with $\tilde\chi(\mathcal{L}_{K_{2,3}}([3])) = 5$).
   - Combining $\varepsilon_q(K_{2,k}) \le 2$ with Engström's local degree threshold $2k + 2 \le r - dq$ yields zero-extra-vertex ($n = N$) realizations of $K_{2,k} \notin \mathscr{B}$ for all $k \le \lfloor(r-dq-2)/2\rfloor$ (e.g., $K_{2,3}$ at $r=12, 15, 20$; $K_{2,6}$ at $r=30$).
4. **Closed-Form Classification of Theorem 1.1 / 1.2, Table 2 Audit, & Universal Small-Prime-Power Paradox:**
   - Exact biconditionals yield $\ell_{\max}^{\mathrm{main}}(r) = \min(\lfloor\frac{r+1}{2}\rfloor, \lfloor\frac{b(r)+4}{2}\rfloor)$ and $\ell_{\max}^{\mathrm{small}}(r, q, d) = \min(\lfloor\frac{r+1}{2}\rfloor, q+2, \lfloor\frac{q+7}{2}\rfloor, \lfloor\frac{r-dq+2}{2}\rfloor)$.
   - Full audit of all 13 composite $r \le 30$ (exact 7 improved rows $r \in \{12, 15, 20, 21, 24, 28, 30\}$) plus two infinite universal families of the **Small-Prime-Power Paradox** ($q_1 \ge 4, q_2 = q_1 + 1$ and odd $q_1 \ge 3, q_2 = q_1 + 2$ at $r = q_1 q_2, d = q_1 - 1$) where $b(r) = q_2$ is forbidden in Theorem 1.2 while $q_1 < b(r)$ is allowed and strictly beats Theorem 1.1.

## Verification

- **Python Exact $\mathbb{Z}/\mathbb{Q}$:** `verify_tverberg_star_collapse_bipartite.py` — `OVERALL: ALL PASS`, SHA-256 `e16d8401017f9f78821381e984ea3f35d6a981204438cd7844f9e9568a374e73`.
- **Lean 4.36.0:** `TverbergStarCollapseBipartite.lean` — `10/10` theorems, `-DwarningAsError=true`, `EXIT 0` (`3.15s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`2` literally 0-axiom, `8` `[propext, Quot.sound]`).
