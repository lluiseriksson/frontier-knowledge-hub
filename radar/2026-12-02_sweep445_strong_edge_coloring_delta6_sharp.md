# Sweep #445 — `arXiv:2612.00031` (On Strong Edge-Coloring of Graphs with Maximum Degree 6)

- **Contrib:** #428 | **OPP:** `OPP-2026-12-02-474` | **LEM:** `LEM-2026-12-02-14734`
- **Authors:** Xiaolei Lu & Yong-De Feng (`math.CO`)
- **Contribution:** `contributions/2026-12-02_strong_edge_coloring_delta6_sharp/`
- **Headline Improvements:**
  - **STRICTLY STRONGER MAIN THEOREM (`mad(G) < 68/13` vs `26/5`):** proves $\chi'_s(G) \le 45$ for every graph $G$ with $\Delta(G) \le 6$ and $\mathrm{mad}(G) < \mathbf{68/13 \approx 5.2308}$ (improving Lu–Feng's $26/5 = 5.20$ by $+2/65$), while **eliminating Claims 2.11 and 2.12** (the 11-edge Combinatorial Nullstellensatz) from the main proof!
  - **Generalized 9-Edge Reduction Lemma:** proves $H - \{u, v_1\}$ greedily reduces all $7$ states with $k \ge 3$ $4$-neighbors and $c_6 \le 1$ $6$-neighbors (leaving exactly $14$ surviving states; tightest witness $(k=3,b=2,c_6=1) \to [1,5,5,5,6,6,11,11,11]$).
  - **Two-Stage Semi-Good Relay Discharging (`(R1a)–(R6)`):** using Claim 2.9, each semi-good $5$-vertex ($r=4$) receives $\frac{5}{16}\varepsilon$ per $6$-neighbor and relays $\frac{1}{4}\varepsilon$ to its unique $5^-$-neighbor when it is a relay-supported super-bad $5$-vertex, driving $6$-vertex spending on super-bad neighbors to $0$ whenever $k+b \ge 3$, yielding $c_{\mathrm{unif}} = 2/13$ and exact sharpness of $68/13$.
  - **Kernel-Certified 11-Edge Vandermonde Coefficient & Super-Bad Pair Isolation:** brute-force certifies $[x^\alpha]P = +1$ over all $4096 \times 6 \times 24$ combinations directly in the Lean 4.36.0 kernel (0 axioms!) and proves the same polynomial rules out ANY 3rd $5^-$-neighbor ($|L(uw_3)| \ge 3 > 0 = \alpha_6$).
  - **Verification:** `verify_strong_edge_coloring_delta6_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `afd2abb02d855e14ef9c5c54be232950edcfffe6a7213fc0168d56f49a895fd7`) + `StrongEdgeColoringDelta6Sharp.lean` (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `15` axiom-free).
