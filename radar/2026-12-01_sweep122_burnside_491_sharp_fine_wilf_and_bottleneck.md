# Radar Sweep #122 — Free Burnside Groups: 557 to 491 (`arXiv:2611.40101`)

- **Date:** 2026-12-01
- **Source:** Elias Judin & Stefano Rocca, *"Free Burnside groups of odd exponent: from 557 to 491"* (`arXiv:2611.40101`, `math.GR`)
- **Opportunity ID:** `OPP-2026-12-01-144`
- **Contribution #135:** [`contributions/2026-12-01_burnside_491_sharp_fine_wilf_and_bottleneck/NOTE.md`](../contributions/2026-12-01_burnside_491_sharp_fine_wilf_and_bottleneck/NOTE.md)
- **Target Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/algebra-formal`

## Summary of Unconditional Contributions
1. **Exact Sharp 2-Letter Fine–Wilf Strengthening of `Lemma 1` (`lem:two-end`) + Unimprovability:** Proves unconditionally $x + y \le d + \rho - 3$ (tightening Judin–Rocca's $x + y \le d + \rho - 1$ by $+2$, strengthening surviving length from $L' > (q - 61) d$ to $L' \ge (q - 61) d + 3$, and ruling out $d = 2$ completely) via sharp Fine–Wilf Cayley-cycle union threshold $d + g - \gcd(d, g) \le d - 2 + u + v$. Proves exact unimprovability for every $d \ge 3$ via $a = 0^{d-2} 1 0$ (`8,833` exhaustive primitive configs + 0-axiom Lean 4 cert).
2. **Exact 5-Way Simultaneous Bottleneck Wall at $n = 491$ & Parametric Law $n_{\min}(\tau) = 32\tau + 11$:** Proves that the core recognition/certification inequalities hold iff $h \ge 16\tau + 5 \iff n \ge 32\tau + 11$ (hitting exact zero slack on all 5 binding constraints at $\tau = 15, n = 491$ and quantifying that $\tau = 14$ would drop the wall to $459$).
3. **Zero-`Classical.choice` Formalization of `Lemma 2` & Overlap-Free Certification (`k = 2`):** Formalizes the Fine–Wilf step, interval-visit neighbor uniqueness of `lem:ordered-turns`, and a 0-axiom kernel cert that every `0 x 0 y 0` contains a forbidden overlap `000` or `01010`.

## Verification
- **Python (zero-float):** `python -W error contributions/2026-12-01_burnside_491_sharp_fine_wilf_and_bottleneck/src/verify_burnside_491_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `dde856c4411c8021c1f0e7e21dfa54fc72a3e1a89399b474cf20dbf0243aae83`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `contributions/2026-12-01_burnside_491_sharp_fine_wilf_and_bottleneck/lean/Burnside491Sharp.lean` -> `EXIT 0`, `8/8` theorems (`3/8` literally 0-axiom), `0 sorry`, `0 warnings`, `0 Classical.choice`.
