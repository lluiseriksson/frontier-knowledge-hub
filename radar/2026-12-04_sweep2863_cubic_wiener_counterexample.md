# Sweep #2863 — Cubic Wiener-Index Counterexample $H_{36}$: Full 9-Graph Audit, $k=6$ $\Gamma$-Orbit Extension & General $(r,D)$ Penalty (`arXiv:2612.04745`)

- **Source:** Mark Vladimir Prizmic, *A cubic counterexample to the minimum-diameter conjecture for the Wiener index of regular graphs*, `arXiv:2612.04745` (`math.CO`).
- **Contribution:** [`contributions/2026-12-04_cubic_wiener_counterexample/NOTE.md`](../contributions/2026-12-04_cubic_wiener_counterexample/NOTE.md) (Contrib #2788, `OPP-2026-12-04-2886`, `LEM-2026-12-04-333315619`).
- **Key New Results & Independent Audits:**
  1. **General $(r, D)$ Multi-Radius Short-Cycle Wiener Penalty Theorem:** Proved $\mathrm{W}(G) - \mathrm{W}^*(r,n) \ge D - 1$ for ALL $r \ge 3, D \ge 3$ and girth $\ell \le 2D - 2$, generalizing Lemma 2.4 (`D=4 -> +3`), strictly sharpening $C_3$ (`+6`), $C_4$ (`+8`), $C_5$ (`+5`) at $D=4$, and yielding `+2` for quartic $D=3$.
  2. **Independent Lemma 4.1 $\Gamma$-Orbit Enumeration (`|\Gamma|=3,072`) + NEW $k=6$ Extension:** Independently reproduced `[1,1,5,15,47,100]` (`169` total for $k \le 5$) and extended to $k = 6$ (`171` orbits, `340` total for $k \le 6$, covering the $n=34$ $e_{33} \le 6$ regime).
  3. **Full Pure-Stdlib Audit of All 9 Appendix Graphs:** Certified $H_{36}$ (54-edge list = `graph6`, 3-connected, girth 7, diam 5, `14` heptagons, `|Aut|=2`, `W=1928`, far pairs `{(2,22),(25,32)}`), `cubic36_diam4_W1932`, and all 7 transmission-minimal cubic graphs ($n=24..34,38$).
- **Verification:** Python `-W error` `ALL PASS` (`15,693 ms`, SHA-256 `325952a2b08c33579080537d2f24416757f605b0c36d16925598dba1fdd31049`), Lean 4.36.0 `20/20` constructive (`0 sorry`, `0 warnings`, `0 Classical.choice`).
