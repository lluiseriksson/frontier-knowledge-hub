# Radar Sweep #346 — Exact Minimum Core Order ($d+5$), Universal Phantom Core-Atomic Families, Inductive $f_1(x)$ EGF Upgrade & $d \ge 8$ Tail Collapse (`arXiv:2612.01128`)

- **Date:** 2026-12-02
- **Target Paper:** Oren Dubin & Yuval Peled, *"On the structure of minimally $K_r$-weakly saturated graphs"*, [`arXiv:2612.01128`](https://arxiv.org/abs/2612.01128)
- **Contribution:** `#328` (`contributions/2026-12-02_min_kr_wsat_structure_sharp/`)
- **Opportunity ID:** `OPP-2026-12-02-374`
- **Verification:** `verify_min_kr_wsat_structure_sharp.py` (`python -W error`, zero-float exact $\mathbb{Z}/\mathbb{Q}$, `OVERALL: ALL PASS`, SHA-256 `2108cd55cfdef808f08aa1201c0aefc529a952d9bbfb037f7f215373aa6f5378`) + `MinKrWsatStructureSharp.lean` (`20/20` Lean 4.36.0 theorems, `LEAN_EXIT=0`, `2.77s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

## Key Upgrades
1. **Exact Minimum Core Order $n_{\min}^{\mathrm{core}}(d) = d + 5$ (ALL $d \ge 2$):** 6-line separator proof that NO minimally $K_{d+2}$-wsat graph on $n \le d + 4$ vertices has $\delta(G) \ge d + 1$ (at $d=2$: $10 > 9$ edge contradiction; for $d \ge 3$: exact $\binom{d}{2} - 2$ separator edges force zero step-1 percolation in both adjacent & disjoint cases; verified on all 18 6-edge $\Delta \le 2$ complements), with exact sharpness via the $(d-2)$-fold cone over the Moser spindle $M_7 \vee K_{d-2}$ (kernel-verified $K_4$-percolation on $M_7$).
2. **Strict Non-Surjectivity of $G \mapsto \mathcal{A}(G)$ & Universal Phantom Core-Atomic Families:** Constructed explicit 4-atom cone-phantom core-atomic families $\mathcal{F}_d^*$ on $d+4$ vertices ($\ge 45\binom{d+4}{6}$ phantoms for every $d \ge 2$, none realizable since $K_{3,3}$ and $K_3 \square K_2$ admit zero step-1 $K_4$-percolation moves); exact $d=2$ census through $n=6$ (`1, 6, 100, 3285` vs `1, 6, 100, 3330`, proving all `45` phantoms at $n=6$ are precisely the `45` core-atomic families).
3. **Non-Containment Lemma ($A \not\subseteq S$) & Quasiconvex Inductive $f_1(x) = e^x - 1$ EGF Upgrade:** Injects free $+\log(1-u^{d+1})$ and quasiconvex $f_1(x)$ EGF ($g'(u) = ((d-1)\ln u + x)/(1-u)^2$), zero-float certifying strictly larger exponential gaps $\gamma_d$ across ALL $d = 2 \dots 10$ (up to **`7.29×`** at $d = 4$, `1.76×` at $d=2$, `1.74×` at $d=5$).
4. **Analytic Tail Threshold Collapse ($d \ge 11 \to d \ge 8$):** Eliminates $d = 8, 9, 10$ from Dubin–Peled's numerical table via zero-float certified analytic margin at $\beta_d = (d-2)/(2d)$.
