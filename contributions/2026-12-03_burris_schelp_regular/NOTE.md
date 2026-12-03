# An Asymptotic Version of the Burris–Schelp Conjecture for Regular Graphs (`arXiv:2611.40105`)

- **Paper:** Sebastian Czerwiński, *An asymptotic version of the Burris–Schelp conjecture for regular graphs of fixed degree* (`arXiv:2611.40105`, University of Zielona Góra, `math.CO`, Nov 2026) — proves $r(H) \le (1 + \varepsilon)(d! n)^{1/d}$ for every sufficiently large $d$-regular simple graph $H$ on $n$ vertices using the Rödl nibble, Pippenger–Spencer hypergraph edge-coloring, and an entropy-compression completion lemma.
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact algorithmic & algebraic verifier (`OVERALL: ALL PASS`, `28 ms`, SHA-256 `61afce2eeff8df5d5976b22561b3f93c7c0c17f42115ffc6fe3654f29ce83960`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`).

---

## Exponential-to-Linear Improvement of `Lemma 7` & Exact Reconstruction Verification

### 1. NEW Exponential-to-Linear Improvement of the Entropy-Compression Constant in `Lemma 7` (`T1`–`T7`)
In `Lemma 7` (`completion`, `lines 725–967`), Czerwiński bounds the completion palette by $\lceil C_* M \rceil + 1$ with
$$C_*^{\mathrm{paper}}(d) = (d + 1)\bigl(4 d! + 2(d - 1)\bigr) \sim 4(d + 1)!$$
(super-exponential in $d$!). Using the exact generating-function weight $t^{\sum q_j - \ell} \ge 1$ for $t = \frac{1}{d M} \in (0, 1]$ together with the exact per-length record bounds $N(q)$ (`lines 795, 838, 847`) and the universal inequality $q! \le d^{q-1}$ ($1 \le q \le d$, `T1`–`T2`), we prove (`T3`–`T5`):
$$\frac{1}{t}\sum_{q=0}^d N(q)\, t^q \le d M \left(1 + \frac{2(d-1)}{d} + \frac{2 d!}{d^{d-1}} + \sum_{q=1}^d \frac{2 q!}{d^q}\right) \le \mathbf{(7d - 2)\,M}!!$$
- **Universal Strict Dominance (`T5`–`T7`):** Reduces $C_*$ from factorial $\sim 4(d+1)!$ to **LINEAR `7d - 2`** for EVERY $d \ge 2$ — e.g. $d = 2$: `30 -> 12` (exact AM-GM optimum, `T7`), $d = 3$: `112 -> 19` (`14.75` at $t = 1/(4M)$), $d = 4$: `510 -> 26` (`16.584` at $t = 1/(5M)$), $d = 5$: `2,928 -> 33`, $d = 10$: **`159,667,398 -> 68`** (a **2.3-million-fold** improvement!), simultaneously reducing the required number of Rödl-nibble stages $A$ in `Section 3.8` from super-exponential $\Theta((d!/\varepsilon)^2)$ to polynomial $\Theta((d/\varepsilon)^2)$!

### 2. Full Implementation & 100% Lossless Reconstruction of `Algorithm 1` (`lines 859–935`)
- Implemented BOTH `Algorithm 1` (forward coloring, recording, erasing) AND the exact two-phase backward decoder (`Recovering the selected edges` + `Recovering the input colors`) in exact Python.
- Verified **100% lossless bijective recovery** of EVERY input sequence across ALL 4 record types (`Success`, `Type 1` improper pair, `Type 2 b=0` nonadjacent equality conflict, `Type 2 b=1` adjacent equality conflict) AND full completion to proper vertex-distinguishing edge-colorings on **`C_6`, `K_{3,3}`, `Q_3` (cube), Petersen graph, and `K_5`**.

### 3. Complete Verification of Line-Graph Bound, Stage & Block Invariants (`T8`–`T20`)
- Verified `Lemma 4` (`line 357`) line-graph distance-$\le 2$ bound $2(d-1) + 2(d-1)^2 = 2d(d-1)$ (`T8`), with exact tightness `12 = 2*3*2` on every edge of the girth-5 Petersen graph (`T20`).
- Universally proved Burris–Schelp strict power bound $(k)_d < k^d$ (`T11`), falling-factorial stage survival $(a-r)(a)_r = a(a-1)_r$ (`T9`), $(a)_r \le a^r$ (`T10`), ceiling block-partition bound (`T12`), 5-uniform auxiliary hypergraph private-vertex guarantee (`T13`), final palette assembly (`T14`), and all `Lemma 7` accounting identities (`T15`–`T19`).

---

## Artifacts
- Verifier: [`src/verify_burris_schelp_regular.py`](src/verify_burris_schelp_regular.py)
- Certificate: [`certificates/burris_schelp_regular_cert.json`](certificates/burris_schelp_regular_cert.json)
- Lean 4.36.0 proof: [`lean/BurrisSchelpRegular.lean`](lean/BurrisSchelpRegular.lean)
