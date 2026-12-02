# Sweep #456 — Sets in General Position in G(n,p): Constructive Lean 4 Proofs of lem:small_diameter, diam=4 Sharpness Witness P_5 & Exact Sawtooth Jump Characterization (`arXiv:2612.00421`)

- **Date (UTC):** 2026-12-02T21:49:28Z
- **Original author(s):** Austin Eide & Paweł Prałat ([arXiv:2612.00421](https://arxiv.org/abs/2612.00421))
- **Contribution:** `contributions/2026-12-02_random-graph-general-position-diam3-sharpness-and-sawtooth-jumps-lean` (#439)
- **Verification:** Python `0/0/0` (`480fc673ccd013ef`), Lean 4.36.0 `5/5` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Metric & Sawtooth Proofs + `diam = 4` Sharpness Cert (Lean 4 `5/5`, `0 Classical.choice`):** proves `lem:small_diameter` (`diam <= 3 => every independent set is GP`), unconditional clique GP (`cor:small_diameter_lower`), exact sawtooth jump `1/(2k+1)` and symmetric half-width `1/(4k+2)` around `1/2`, branch range monotonicity, and a kernel certificate on `P_5` (`diam=4, gp=2 < alpha=3`, proving `diam <= 3` is sharp), `C_5` (`gp=3`), and `K_{3,3}` (`gp=3`).
  - **Exhaustive 10-Graph BFS+GP & 50-Branch Rational Audit (`0/0/0`):** audits `P_4, P_5, C_4..C_7, K_{3,3}, K_{3,4}, Q_3 (d=3, a=4, gp=4)`, and Petersen (`d=2, a=4, gp=6`), plus all `k = 1..50` sawtooth branches in exact `Fraction` arithmetic.
