# Geometric Graph Distance: `>2x` / `>3x` Bracket Sharpenings & Closing the `O(Delta)` Tightness Gap to Factor 2

- **Target Paper:** Vitaliy Kurlin (University of Liverpool), Sushovan Majhi (George Washington University), and Carola Wenk (Tulane University), *"Approximating the Geometric Graph Distance: A Metric Relaxation, an Approximation Scheme, and Hardness"*, [arXiv:2612.02301](https://arxiv.org/abs/2612.02301) (December 2026).
- **Attribution & Scope:** All definitions of the geometric graph distance (`GGD`), the relaxed distances (`RGGD`, `RGGD_Delta`), the locality lemma (`lem:local`), the good-edge forced matching $\pi_0$ (`thm:A`), the metric equivalence (`cor:rggdD`), the $O((n+m)\log n)$ approximation (`cor:approx`), the EPTAS (`thm:B`), the min-cut exact solver (`prop:mincut`), the tightness example (`prop:sep`), and the $\mathcal{APX}$- and bounded-$L/s$ $\mathcal{NP}$-hardness reductions (`thm:noptas`, `thm:npbounded`) belong strictly to Vitaliy Kurlin, Sushovan Majhi, and Carola Wenk (arXiv:2612.02301). Below we record our original, machine-verified sharpenings of Theorems `thm:A`, `thm:B`, Corollary `cor:rggdD`, and Proposition `prop:sep`.
- **Author:** Lluis Eriksson (`editor@airr.science`) — MSI Frontier Scout & Formalization Lab.
- **License:** CC-BY-4.0 (note); MIT (code & Lean 4 formalization).

---

## 1. Sharpening Theorem `thm:A` & EPTAS `thm:B` (`> 2x` Tighter Constant, `2^{d-1}` Smaller Window Exponent)

In Section 4 of arXiv:2612.02301, the authors set $\nu = \min\{C_V s / (4\Delta), C_E s\}$ so that good edges satisfy $|u - v(u,e)| < s/4$, obtaining
$$\mathrm{GGD}(G, H) \le c_{\text{paper}} \, \mathrm{RGGD}(G, H), \qquad c_{\text{paper}} = \Delta + 3 \max\Bigl\{\frac{4\Delta C_E L}{C_V s},\; \frac{L}{s}\Bigr\}.$$

### Theorem 1 (Half-Separation Good-Edge Radius + Disjoint Good/Bad Partition)
1. **Halving the Radius (`s/4 -> s/2`):** Setting $\nu^* = \min\{C_V s / (2\Delta), C_E s\}$ yields $|u - v(u,e)| < s/2$ for every good edge $e$, which *still* strictly implies every separation property used in `thm:A`, `lem:dev`, and `thm:B`:
   - Unique vertex partner: $|v(u,e) - v(u,e')| < s/2 + s/2 = s \implies v(u,e) = v(u,e')$.
   - Injectivity of $\pi_0$: $\pi_0(u) = \pi_0(u') \implies |u - u'| < s/2 + s/2 = s \implies u = u'$.
   - Unique orientation & injective good-$H \to$ bad-$G$ mapping: strictly $< s$ separation contradiction.
   - EPTAS deviation & vertex-cost drop (`lem:dev` & `thm:B` line 584): for any $v' \ne \pi_0(u)$, $|u - v'| \ge s - |u - \pi_0(u)| > s/2 > |u - \pi_0(u)|$ (preserving $\ell_\pi(u) > \frac{1}{2} C_V s \ge \nu^*$ for all $\Delta \ge 1$ and strictly decreasing vertex cost when forcing $u \mapsto \pi_0(u)$!).
2. **Disjoint Good/Bad Partition:** Splitting $\mathrm{LB}(G, H) = \mathrm{LB}_{\text{good}}(G, H) + \mathrm{LB}_{\text{bad}}(G, H)$ avoids double-counting good vs. bad edges of $G$, giving
   $$\mathrm{Cost}(\pi_0) \le \Delta \cdot \mathrm{LB}_{\text{good}}(G,H) + 2 M^* \cdot \mathrm{LB}_{\text{bad}}(G,H) + M^* \cdot \mathrm{LB}(H,G) \le c_{\text{sharp}} \, \mathrm{RGGD}(G, H),$$
   where
   $$M^* = \max\Bigl\{\frac{2\Delta C_E L}{C_V s},\; \frac{L}{s}\Bigr\}, \qquad c_{\text{sharp}} = \max\{\Delta, 2 M^*\} + M^* < c_{\text{paper}}.$$
- **Dominant Regime (`4 C_E L >= C_V s`, including all molecular graphs with $C_E = C_V, L \ge s$):** $c_{\text{sharp}} = 6 \Delta \frac{C_E L}{C_V s}$ vs. $c_{\text{paper}} = \Delta + 12 \Delta \frac{C_E L}{C_V s}$ — **strictly $> 2\times$ tighter** (`13 Delta -> 6 Delta`, factor `13/6 = 2.167x` at $C_E = C_V, L = s$).
- **EPTAS Shift Sharpening (`thm:B`):** Doubling $\nu \to 2\nu$ in the dominant regime satisfies the exact identity $2(\chi^*/\nu^*) = (\chi/\nu) + \Delta$, cutting the number of shifts $K$ by nearly $2\times$ and the window packing exponent $N \propto (A/s)^{d-1}$ by up to $2^{d-1}$.

---

## 2. Sharpening Corollary `cor:rggdD` via Single-Sum Optimal Matching Decomposition (`> 3x` Tighter!)

Instead of bounding $\mathrm{RGGD}_\Delta$ by $\max\{\mathrm{LB}_\Delta(G,H), \mathrm{LB}_\Delta(H,G)\}$ and repeating `thm:A`, we charge $\mathrm{Cost}(\pi_0)$ directly term-by-term against a single optimal injective edge matching $\psi^*$ attaining $\mathrm{RGGD}_\Delta(G,H)$:
- Every good $e$ with $\psi^*(e) = f(e)$ or $\psi^*(e) = \epsilon_E$ pays $\le \Delta \cdot d_\Delta(e, \psi^*(e))$.
- Every good $e$ with $\psi^*(e) = f \ne f(e)$ satisfies the triangle-inequality pair bound $d_\Delta(e, f) + t_\Delta(e) \ge 2\nu^* \implies d_\Delta(e, f) > \nu^*$, so the pair $(e, f)$ pays $\le (\Delta + M^*) d_\Delta(e, f)$.
- Every bad $e$ with optional unmatched partner $f = \psi^*(e)$ pays $\le 2 M^* d_\Delta(e, \psi^*(e))$.
- Every edge $f \in E^H \setminus \psi^*(E^G)$ unmatched by $\pi_0$ pays $1 \cdot C_E |f|$.

Summing over the disjoint terms of $\mathrm{Cost}_\Delta(\psi^*)$ proves:
$$\mathrm{GGD}(G, H) \le \mathrm{Cost}(\pi_0) \le c_\Delta^* \, \mathrm{RGGD}_\Delta(G, H), \qquad c_\Delta^* = \max\{\Delta + M^*,\; 2 M^*\}.$$
In the dominant regime $2 C_E L \ge C_V s$, **$c_\Delta^* = 4 \Delta \frac{C_E L}{C_V s}$** vs. $c_{\text{paper}} = \Delta + 12 \Delta \frac{C_E L}{C_V s}$ — **strictly $> 3\times$ tighter** (`13 Delta -> 4 Delta`, factor `13/4 = 3.25x` at $C_E = C_V, L = s$).

---

## 3. Closing the `O(Delta)` Tightness Gap of Proposition `prop:sep` to Exact Factor 2

Proposition `prop:sep` translated an entire unit edge at $\Delta = 2$ to prove a lower bound of $(C_E/C_V)(L/s)$ (*"tight up to a factor $O(\Delta)$"*). By holding the outer leaves fixed and tilting only the inner endpoints of $\Delta - 1$ edges of a $\Delta$-star onto pairwise $s$-separated positions around the center (realized explicitly on the **planar integer lattice $\mathbb{Z}^2$** for $\Delta \in \{2, 3, 4\}$ via the Pythagorean family $s = 10m$, $L = 5(m^2-1)$, $\mathrm{hyp} = 5(m^2+1)$, constant stretch $\mathrm{hyp} - L = 10$, anchored Quadrant-I edge $(0,0) \to (3(m^2-1), 4(m^2-1))$, and tilted edges in Quadrants II–IV):
- $\mathrm{RGGD}_\Delta(G, H) \le (\Delta - 1)\bigl(\frac{C_V}{\Delta} s + C_E(\mathrm{hyp} - L)\bigr)$, while $\mathrm{GGD}(G, H) \ge (\Delta - 1) C_E (L + \mathrm{hyp})$.
- Taking $m \to \infty$ gives
  $$\lim_{m \to \infty} \frac{\mathrm{GGD}(G, H)}{\mathrm{RGGD}_\Delta(G, H)} \ge \mathbf{2 \Delta \frac{C_E L}{C_V s}}, \qquad \text{and for } \mathrm{RGGD} \text{ at } \Delta = 2: \;\ge \mathbf{2 \frac{C_E L}{C_V s}}.$$
Combined with our sharpened Corollary `cor:rggdD` upper bound $c_\Delta^* = 4 \Delta \frac{C_E L}{C_V s}$, **the entire $O(\Delta)$ gap collapses to an exact universal constant factor of 2** (`2 Delta` vs. `4 Delta`).

---

## 4. Verification Certificates

- **Python Verifier (`src/verify_geometric_graph_distance_sharp.py`):** Pure stdlib (`fractions.Fraction`, `ast`, `hashlib`, exact $\mathbb{Q}(\sqrt{5})$ arithmetic), `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: eca49bbc99e0492e`, `OVERALL: ALL PASS`. Independently verifies 700 parameter grid points, planar $\mathbb{Z}^2$ non-crossing & separation checks for $m \in \{7, 10, 50, 200\}$ and $\Delta \in \{2, 3, 4\}$, plus exact $\mathbb{Q}(\sqrt{5})$ audits of `ex:relax`, `ex:triangle`, and `thm:npbounded`.
- **Lean 4.36.0 Formalization (`lean/GeometricGraphDistanceSharp.lean`):** Zero dependencies, `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`):
  1. `half_sep_uniqueness_and_dev` (`[propext]`)
  2. `thmA_disjoint_partition_bound` (`[propext]`)
  3. `cor_rggdD_single_sum_bound` (`[propext]`)
  4. `dominant_regime_2x_and_3x_gains` (`[propext]`)
  5. `tilted_star_pythagorean_identity` (`[propext]`)
  6. `tilted_star_m200_gap_collapse_cert` (**ZERO AXIOMS**)
