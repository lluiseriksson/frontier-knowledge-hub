# Audit & Verification Note — arXiv:2612.06102

**Title:** Guillotine Cuts for Rectangle Packings and Independent Sets  
**Authors:** Rishikesh Gajjala (Pramaana Labs), Rajiv Raman (IIIT-Delhi), Saurabh Ray (NYU Abu Dhabi)  
**arXiv ID:** `arXiv:2612.06102` (`cs.CG` / `math.CO`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #308 (Sweep `#4682`, Contrib `#4580`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — all quantitative bounds, probabilistic sampling estimates, split-counting arguments, iterated-logarithm recurrences (`log*` in natural base $e$), leaf-budget optimizations (`k = O_eta((1 + log n)^3)`), and weighted rounding factors in `guillotine-cuts.tex` (2,113 lines) verify algebraically and combinatorially without error.

Key structural & technical highlights verified from source:
1. **Tight Worst-Case Guillotine Separation $f(n) = \Theta(n / \log^* n)$ (Sections 2–4):**
   - *Coordinate normalization & cut perturbation (`l:cut-gp`):* End-before-start tie-breaking ranks coordinates into $\{1, \dots, 2n\}$, strictly preserving both interior disjointness (`end <= start`) and guillotine cut separability; tiny non-input perturbations give distinct cut coordinates while preserving all rectangle-cell positive-area incidences.
   - *Initialization (`l:init`, $\alpha = 1/192$):* Using Berman–DasGupta–Muthukrishnan (`3s - 1` leaves), at least $u \ge n/3$ rectangles have $\le 3$ leaf fragments ($u + 4(n-u) \le 3n - 1$). Excluding $\le G$ uncut rectangles and taking the majority orientation yields $|\F_0| \ge (n/3 - G)/2$. Independent $1/2$-sampling of bars keeps $\ge |\F_0|/4 \ge n/24 - O(G)$ targets (each $3$-fragment rectangle is crossed by at most $1$ secondary bar). Chain-pairing along $\le 2G-1$ one-child chains yields $s = O(G)$ retained bars; wall trimming + alternating bar marking ($1/8$ survival) yields $K$-boxes with total load $\ge n/192 - O(KG)$.
   - *Shallow Tiling & Grouping (`l:tiling`–`l:round`):* Sampling top edges at rate $q = 1/(2D)$ gives ratio $P_q(Q)/P_{q/2}(Q) = 2^{d_Q}\bigl(\frac{1-q}{1-q/2}\bigr)^{s_Q} \le 16 e^{-qs_Q/2}$. Refining cells gives $O(p/D)$ cells, each meeting $O(D)$ boxes, losing $O(p\log D)$ locally (`l:shallow`). Combining $f$ full tiles ($2M$ targets each) and $b$ residual tiles under a $2(f+b)-1$ BSP tree gives $\le f+b-1$ splits, hence $v \le u + b$ doubly-split full tiles and total loss $O(G + p\log D + mD/M + Mp/D)$. Choosing $D_i = \lceil e^{\sqrt{k_i}} \rceil$, $M_i = \lceil \sqrt{k_i} \rceil D_i$ guarantees $k_{i+2} \ge e^{k_i}$ (strictly for $k_i \ge 81$) and total rounds $T = O(\log^* n)$ (`th:lower`).
   - *Existential Upper Bound (`l:interval`–`th:upper`):* Prefix-optimum gap intervals satisfy exact subadditivity, yielding step parameters $|\F'| = N(2n+G)$ and $g(\F') \le 2NG + NG/C$ (`N = C^G`). Choosing $C = \lceil 2r_t + 1 \rceil$ ensures $r_{t+1} \ge \frac{r_t + 1/2}{1 + 1/(2C)} \ge r_t + 1/4$, $\ln C \le 2r_t$, and $8n_{t+1} \le 24 n_t e^{2n_t} \le e^{8n_t}$, giving $\log^*(8n_t) \le t + \log^* 8 = t + 2$ (iterated natural logarithm) and $g(\F) \le 8n / \log^* n$.

2. **Polynomial-Time $(2+\varepsilon)$-Approximation (Sections 5–6):**
   - *Unweighted DP + $\Stop(Q)$ (`thm:main`, `l:stop`, `l:certificate`):* Setting $\eta = 1 - \sqrt{2/(2+\varepsilon)}$ and $\rho = \eta/2$ gives $(1-\rho)^2 \ge 1 - 2\rho = 1 - \eta$ and $(1-\eta)^2 / 2 = 1/(2+\varepsilon)$. Paired horizontal-first / vertical-first cut implementations of Adamaszek–Wiese separators limit doubly-cut rectangles via geometric charging $\sum_{j=0}^{L-1}(2/3)^j/k < 3/k$ to $O(m L \ell^2 / k)$, improved to cubic leaf capacity $k = O_\eta((1+\log n)^3)$ via shallow tilings and Lipton–Tarjan planar separators (`l:certificate-cubic`). For $L \ge 1/\eta$, $(L/\eta)^9 \le L^{17}/\eta$ reconciles uniform $\varepsilon^{-1}$ polylog dependence.
   - *Weighted Rounding (`l:weight-rounding`, `th:approx`):* Choosing $\Delta = \gamma M / N$ loses $\le \gamma \OPT$, at most doubles the weight ratio, and with $\gamma = \frac{\varepsilon}{2(2+\varepsilon)}$ achieves **exact equality** $\frac{1-\gamma}{2 + \varepsilon/2} = \frac{1}{2+\varepsilon}$ (and strict $\frac{1-\gamma}{1+\varepsilon/2} > \frac{1}{1+\varepsilon}$ for $a=1$).

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_guillotine_cuts_rectangle_packings.py`):**
   - Runs under `python -W error` using pure stdlib integer / `fractions.Fraction` arithmetic.
   - Exact guillotine DP (`exact_guillotine_opt`) on the paper's seed-194 23-rectangle packing embedded in `guillotine-cuts.tex` (lines 326–335) and on explicit `Lemma l:step` base constructions (`n_0=1 -> n_1=9, G_1<=7`).
   - Exact rational Taylor certification of $e^{-q/2} \ge \frac{1-q}{1-q/2}$, $24 n e^{2n} \le e^{8n}$, $(1+t)^2 e^{-t/4} < 12$, tiling/grouping bounds, `log*` step recurrence, DP $\eta$-identities, geometric path-charge $3/k$, and weighted rounding Lemma `l:weight-rounding`.
   - Emits `certificates/guillotine_cuts_rectangle_packings_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/GuillotineCutsRectanglePackings.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled cleanly with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
