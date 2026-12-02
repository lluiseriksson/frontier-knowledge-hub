# Sweep #323 — Online Demand Strip Packing: Exact aFF_{1/2} Simulation Refutation of Lemma 6 (8/3 Collapse), Repaired Narrow-Pair Tight 11/3 Instance & Unique Global Optimality of r=1/2 Alternating Policy (`arXiv:2612.02216`)

- **Date (UTC):** 2026-12-02T13:36:18Z
- **Original author(s):** Sebastian Bruchhold, Franziska Eberle, Georgios Moneftsis, Malin Rau & Albert Vesterlund ([arXiv:2612.02216](https://arxiv.org/abs/2612.02216))
- **Contribution:** `contributions/2026-12-02_online-demand-strip-packing-lemma6-wide-bug-narrow-pair-repair-and-aff-optimality` (#304)
- **Verification:** Python `0/0/0` (`eb9cd9c43135f768`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact `aFF_{1/2}` Simulation Refutation of Lemma 6 (`lem:lb-aff`, `11/3 -> 8/3` Collapse):** Lemma 6's $n$ broad jobs have duration $T - 2\delta > T/2$, so Section 2.1's `aFF_{1/2}` classifies them as **WIDE** (outside all shelves!), letting all $n$ slim jobs pack into **1** single shelf and collapsing the achieved ratio strictly below **$8/3 \approx 2.667$** (an exact $-1$ deficit).
  - **Exact Repaired Narrow-Pair Lower-Bound Construction Attaining Tight `11/3`:** replacing each broad job by two genuinely narrow half-broad jobs of width $(T-\varepsilon)/2 \le T/2$ (same class $k$, triples `(slim, hb, hb)`) fills each shelf to exact width $\varepsilon + 2(T-\varepsilon)/2 = T$, forcing $n$ left-justified shelves at $t=0$ while OPT uses two columns of height $\le 1$, tightly recovering $\mathbf{11/3}$ (`> 3.65` at $k=9$, `> 3.662` at $k=15$).
  - **Unique Global Optimality of `r = 1/2` & Minimax Alternating Orientation (Lean 4):** proves algebraically that $U(r) = \max(2,1/r) + 1 + r/(1-r^2)$ is uniquely minimized at $r=1/2$ (`11/3`), shows the wide-job multiplier `2` blocks the unconstrained dip at $r=4/7$ ($475/132 < 11/3$), and proves strictly alternating L/R is the unique minimax orientation policy (`5/3` vs $\ge 2$ for any adjacent `LL`/`RR`).
