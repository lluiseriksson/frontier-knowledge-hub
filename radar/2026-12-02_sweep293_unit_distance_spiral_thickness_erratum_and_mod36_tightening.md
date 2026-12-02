# Sweep #293 — Unit-Distance & Spiral Thickness of $K_n$: Author-Notifiable Theorem 1.1(2) Erratum Repair & `+8` Mod-36 Tightening (`arXiv:2612.00238`)

- **Date (UTC):** 2026-12-02T10:20:49Z
- **Original author:** Kevin M. Boergens ([arXiv:2612.00238](https://arxiv.org/abs/2612.00238))
- **Contribution:** `contributions/2026-12-02_unit-distance-spiral-thickness-slack-fringe-erratum-mod36-tightening-and-mols-audits` (#273)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 6f303363c1e5bb96`; Lean 4.36.0 `7/7`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable Erratum Repair in Theorem 1.1(2):** fixes three misclassified slack values in the `slack(n) <= 3` partition — true exact partition over all $n \ge 2$ is `slack = 0` at `(2, 3, 8, 13)`, `slack = 1` at EMPTY SET (never occurs!), `slack = 2` at `(29)` uniquely, and `slack = 3` at `(6, 7, 18)`.
  - **Author-notifiable `+8` Mod-36 Tightening & Exact Equality Family:** proves universally (mod 4 and mod 9) that $J(n)=1$ forces $(2m-2)-e \ge 8$, sharpening eq. (88) to $\mathrm{slack}(n) \ge \lceil(3n-4m+13)/18\rceil$ for all $n \ge 20$, with exact equality $18\,\mathrm{slack}(n_s) = 3n_s - 4m_s + 13 = 18(18s^2+4s)$ at $n_s = 108s^2 + 72s + 13$ for all $s \ge 1$ (proving even the $-4/(3\sqrt{3})\sqrt{n}$ second-term coefficient is sharp).
  - Independently certifies Theorem 2.1 (`S_18` unique `(6,4,8)` forcing & 151 canonical orbits), Proposition 1.2, Theorem 2.2 (`n=27,41,42` starters), Lemma 3.1 (`q=4,8`), and Theorem 4.1 (`q=10,14,18` MOLS schedules).
