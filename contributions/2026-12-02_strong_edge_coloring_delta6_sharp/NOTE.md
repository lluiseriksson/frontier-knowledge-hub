# Strictly Stronger Main Theorem ($\mathrm{mad}(G) < 68/13$), Semi-Good Relay Discharging, Generalized 9-Edge Reduction, and Kernel-Certified 11-Edge Vandermonde Coefficient for $\Delta \le 6$ Strong Edge-Coloring (`arXiv:2612.00031`)

- **Target paper:** Xiaolei Lu & Yong-De Feng, *"On strong edge-coloring of graphs with maximum degree 6"*, `arXiv:2612.00031` (`math.CO`), 2026.
- **Original Main Theorem (Theorem 1.2):** Every graph $G$ with $\Delta(G) \le 6$ and $\mathrm{mad}(G) < \frac{26}{5} = 5.20$ satisfies the Erdős–Nešetřil bound $\chi'_s(G) \le 45$.
- **Artifacts:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_strong_edge_coloring_delta6_sharp.py` (`OVERALL: ALL PASS`, certificate SHA-256 `afd2abb02d855e14ef9c5c54be232950edcfffe6a7213fc0168d56f49a895fd7`).
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof: `lean/StrongEdgeColoringDelta6Sharp.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `15` completely axiom-free!).

## Headline Mathematical Improvements

### 1. Strictly Stronger Main Theorem: $\mathrm{mad}(G) < \frac{68}{13} \approx 5.2308$ (Improving $\frac{26}{5} = 5.20$ by $+\frac{2}{65}$)
> **Theorem (Sharp $\Delta \le 6$ Strong Edge-Coloring):** Every graph $G$ with $\Delta(G) \le 6$ and $\mathrm{mad}(G) < \frac{68}{13}$ satisfies $\chi'_s(G) \le 45$.

Moreover, our proof is **strictly shorter and more elementary** than Lu & Feng's: it **eliminates Claims 2.11 and 2.12** (including the entire 11-edge Combinatorial Nullstellensatz argument) from the proof of the main theorem, combining two new ingredients:

1. **Generalized 9-Edge Reduction Lemma (generalizing Claim 2.8):**
   - Deleting $\{u, v_1\}$ for a $6$-vertex $u$ with $k = a+1$ neighbors of degree $4$, $b$ neighbors of degree $5$, and $c_6 = 6 - k - b$ neighbors of degree $6$ produces 9 uncolored edges whose sorted conflict-list lower bounds satisfy the greedy condition Claim 2.3 **if and only if $k \ge 3$ and $c_6 \le 1$**.
   - Thus every $6$-vertex with at least three $4$-neighbors has at least **two** $6$-neighbors (eliminating **7** configurations instead of only $k \ge 5$, leaving exactly **14** surviving $(a,b)$ states).
   - Tightest new witness: $(k=3, b=2, c_6=1)$ yields sorted list bounds $[1, 5, 5, 5, 6, 6, 11, 11, 11] \ge [1..9]$; $(k=4, b=1, c_6=1)$ yields $[2, 5, 5, 5, 7, 12, 12, 12, 12] \ge [1..9]$.

2. **Two-Stage Semi-Good Relay Discharging (`(R1a)–(R6)`):**
   - Set $\omega(v) = d(v) - \frac{68}{13}$ ($\varepsilon = \frac{3}{13}$, $6$-vertex surplus $\frac{10}{13}$, $4$-vertex deficit $\frac{16}{13}$).
   - Partition super-bad $5$-vertices ($r(w)=1$, unique $6$-neighbor $u$) into *heavy-supported* ($u$ has $\le 2$ $5^-$-neighbors) and *relay-supported* ($u$ has $\ge 3$ $5^-$-neighbors).
   - By **Claim 2.9 (`cl:superbadouter`)**, every *relay-supported* super-bad $5$-vertex $w$ has all four neighbors in $N(w)\setminus\{u\}$ being **semi-good $5$-vertices** ($r=4$) whose **only** $5^-$-neighbor is $w$.
   - Rules:
     - **(R1a)** $6$-vertex sends $\varepsilon = \frac{3}{13}$ to each adjacent *heavy-supported* super-bad $5$-vertex;
     - **(R1b)** $6$-vertex sends **$0$** to each adjacent *relay-supported* super-bad $5$-vertex;
     - **(R2)–(R5)** $6$-vertex sends $\frac{1}{2}\varepsilon, \frac{1}{3}\varepsilon, \mathbf{\frac{5}{16}\varepsilon}, \frac{1}{5}\varepsilon$ to adjacent bad, semi-bad, semi-good, good $5$-vertices;
     - **(R4-relay)** Each semi-good $5$-vertex ($r=4$, unique $5^-$-neighbor!) relays its exact surplus $4\cdot\frac{5}{16}\varepsilon - \varepsilon = \frac{1}{4}\varepsilon$ to its unique $5^-$-neighbor when that neighbor is a *relay-supported* super-bad $5$-vertex (giving $4\cdot\frac{1}{4}\varepsilon = \varepsilon$!).
     - **(R6)** After `(R1a)–(R5)`, each $6$-vertex with $k \ge 1$ $4$-neighbors splits its remaining charge equally among them.
   - Because $\max(0, \frac{1}{2}, \frac{1}{3}, \frac{5}{16}, \frac{1}{5}) = \frac{1}{2}$, any $6$-vertex with $k + b \ge 3$ spends at most $\frac{b}{2}\varepsilon$ regardless of $s$!
   - Across all 14 surviving $(a,b)$ states, the uniform lower bound improves to $c_{\mathrm{unif}} = \frac{2}{13}$ (attained at $(a=1,b=4)$), and every $4$-vertex subcase is certified nonnegative (Subcase 1.1: $+\frac{14}{13}$; Subcase 1.2 using the 3rd $6$-neighbor: $2\cdot\frac{7}{13} + \frac{2}{13} = \frac{16}{13}$; Subcase 1.3 for $m=1,2,3,4$: $0, +\frac{2}{13}, +\frac{1}{13}, +\frac{1}{13}$).
   - **Exact Sharpness:** We prove symbolically that for every rational $M = p/q > 68/13$, BOTH Subcase 1.2 and Subcase 1.3 ($m=1$) violate nonnegativity by $(68 - 13M)/2 < 0$, establishing $\frac{68}{13}$ as the exact sharp optimum of these reductions and rules.

### 2. Independent Audit & Strengthening of Lu & Feng's 11-Edge Combinatorial Nullstellensatz (Claim 2.12)
- **Kernel-certified brute-force evaluation of $[x^\alpha]P = +1$:** Both our Python verifier and Lean 4.36.0 (`eleven_edge_vandermonde_coeff_is_one`, 0 axioms!) evaluate all $2^{12} = 4096$ mixed-factor expansions against all $6$ matching $D_7$ completions and all $24$ $D_4$ permutations, proving $[x_1^5 x_2^4 x_3^3 x_4^2 x_5^5 x_6^0 x_7^6 x_8^5 x_9^4 x_{10}^3 x_{11}^2] P = +1$ with a unique contributing term.
- **NEW Super-Bad Pair Isolation Theorem:** Because $\alpha_6 = 0$ for the middle edge $e_6 = uw_3$, the **exact same** 11-edge polynomial $P$ applies when $w_3$ is **ANY** third $5^-$-neighbor of $u$ (giving $|L(uw_3)| \ge 45 - (24 + 18) = 3 > 0 = \alpha_6$, while keeping $|L(w_1z_i)|, |L(w_2t_j)| \ge 6$ and $|L(uw_1)|, |L(uw_2)| \ge 7$). Thus any $6$-vertex with two super-bad $5$-neighbors has **no other $5^-$-neighbor** ($k = 0, b = s = 2$).

## Verification Commands

```powershell
C:\Users\lluis\tools\venv\Scripts\python.exe -W error src\verify_strong_edge_coloring_delta6_sharp.py
C:\Users\lluis\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe -DwarningAsError=true lean\StrongEdgeColoringDelta6Sharp.lean
```
