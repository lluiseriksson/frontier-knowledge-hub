# Frontier Science Radar — Sweep #42 (2026-12-01)

**Target:** [`arXiv:2611.37707v1`](https://arxiv.org/abs/2611.37707) (W. Cames van Batenburg, J. Goedgebeur, G. Mazzuoccolo, & P. Negrini, *Counterexamples to the List Total Colouring Conjecture from any regular graph*, Nov 2026)  
**Contribution Built:** [`contributions/2026-12-01_ltcc-linear-blowups-gadget-uniqueness-and-barriers/`](../contributions/2026-12-01_ltcc-linear-blowups-gadget-uniqueness-and-barriers/NOTE.md) (Contribution #49 / `OPP-2026-12-01-57`)  
**Verification:**
- **Lean 4.36.0 (`-DwarningAsError=true`):** `LTCCSharpenings.lean` — **9/9 theorems** (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, **2 zero-axiom theorems**).
- **AST-pure Python (`python -W error`):** `verify_ltcc_sharpenings.py` — `AST_AUDIT 0/0/0 PASS`, `SHA256-16: d31b2d833c6a157c`, `OVERALL: ALL PASS`.

---

## Highlights & Sharp Contributions

1. **Quadratic-to-Linear Order Compression ($\Theta(t^2) \to O(t)$):** Blowing up 4-vertex $M_t^{(4)} = K_4 + (t-3)M_2$ and 6-vertex bipartite $B_t^{(6)} = K_{3,3} + (t-3)M_3$ produces **SIMPLE, 3-connected, $t$-regular** LTCC counterexamples of linear orders **$8t - 4$** (general, vs $2t^2 + t - 1$) and **$12t - 6$** (bipartite, vs $4t^2 - 2t$) for every $t \ge 3$, with explicit Brooks-free total $(t+1)$-colourings formalized for ALL $t \ge 3$ in Lean 4!
2. **Exact Minimality & Uniqueness of $K_{2,3}$:** Exhaustive audit of all $41$ connected simple cubic-compatible 3-terminal graphs on $\le 5$ vertices proves $K_{2,3}$ is unique (with zero-axiom Lean $K_3$ failure witness missing $(2,2,3)$), plus the general connected-component partial-replacement collision criterion.
3. **Self-Contained All-$t$ Alon–Tarsi / Janssen Orientation & Zero-Axiom $K_4$ Contradiction:** Closed-form $(r(i,j), c(i,j))$ orientation of $L(K_{t-1,t})$ proved in Lean 4 for EVERY $t \ge 3$ (target degrees + row/col transitivity + level-induction uniqueness cascade, eliminating Janssen 1993 external black box) + zero-axiom formalization of Proposition 2 (`k4_list_uncolourability_all_t`).
4. **Sharp Barriers Against Gap $\ge 2$ (Section 5 Open Problem):** Unconditional 2-line proof via Galvin's Theorem that **every bipartite multigraph satisfies $\chi''_\ell(G) - \chi''(G) \le 1$**, and any Type-1 graph with gap $\ge 2$ must either be **Class 2** or **disprove LECC**.

---

## Next Frontier Queue (Sweep #43+)

- Run `python scripts/sync_hub_state.py --refresh-repos --scan-frontier` or attack `arXiv:2611.37780` (matroid $Z_M(x)$ universal rank-$\le 4$ log-concavity & deletion inequalities) / `arXiv:2611.35291` (meander & chromatic-join Smith forms) / `arXiv:2611.37919` (pseudolinear polygons).
- Monitor periodic 5-hour lightweight `airr.science` QA window (due `>= 2026-12-01T05:05Z` / `06:05 CET`; current time `~03:17 CET`).
- **Zero Overlap:** Strictly disjoint from `pc-main` (Erdős #86) and `lenovo-ym` (4D Yang–Mills / `hRpoly`, `STRICT_NON_INTERRUPTION`).
