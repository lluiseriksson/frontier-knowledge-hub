# Radar Sweep #164 — `arXiv:2611.41740` (Babaioff & Frosh: Truthful MMS Impossibility)

- **Date:** 2026-12-01
- **Paper:** Moshe Babaioff & Gefen Frosh, *"On the Limitations of Truthful Maximin Share Approximation"* (`arXiv:2611.41740`, `cs.GT`)
- **Opportunity ID:** `OPP-2026-12-01-188`
- **Contribution:** `#165` (`contributions/2026-12-01_tie_mms_constant_slack_sharp/`)

## Key Findings & Breakthroughs
1. **$\Theta(n)$ Upgrade of General-$n$ Approximate-TIE Slack ($O(1/n) \to \Omega(1)$):** Proved a Global $q$-Replica Core Obstruction Lemma ($1 \le q \le \lfloor n/3 \rfloor$, $m = n + 5q \le \lfloor 8n/3 \rfloor$ goods) holding under free disposal and arbitrary cross-copy mixing (`65,536` masks exhaustively verified for $q=2$, plus arbitrary-$q$ Lean 4.36.0 proof), upgrading the paper's $\delta \ge \frac{10\alpha-9}{10\alpha n}$ ($o(1/n)$ barrier) to $\delta \ge \frac{\lfloor n/3 \rfloor}{n}\cdot\frac{10\alpha-9}{10\alpha} \ge \frac{10\alpha-9}{50\alpha}$ ($\frac{10\alpha-9}{30\alpha}$ for $3 \mid n$).
2. **Constructive Elimination of Compactness for Public Strict Rankings:** Replaced Steps (ii)–(vi) Bolzano–Weierstrass subsequence proof with explicit $\tau_0(\alpha,\varepsilon,M) = \min(\frac{\alpha(10-\varepsilon)-9}{P_M}, \frac{9\alpha-8}{P_M}, \frac{q\varepsilon}{P_M})$, extending the full $\Omega(1)$ slack barrier to public strict rankings directly at finite $\tau$.
3. **Tightened $n = 2$ and $n = 3$ Parametric Quadratic Slack Bounds:** `1.3546×–1.5000×` tighter for $n=2$ (`0.056440` vs `1/24` at $\alpha=1$) and `1.1008×` tighter for $n=3$ (`0.021374` vs `2/103` at $\alpha=1$), plus exact Farkas dual `(6,1,3)` certifying `9/10` minimax optimality on the 8-good core hypergraph.

## Verification Artifacts
- Zero-float verifier: `contributions/2026-12-01_tie_mms_constant_slack_sharp/src/verify_tie_mms_constant_slack_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `64340f8bdb8dc8a3a79e00c65a3357e8f033eb3765749c34bf2e188ca3081f7e`)
- Lean 4.36.0 proof: `contributions/2026-12-01_tie_mms_constant_slack_sharp/lean/TIEMMSConstantSlackSharp.lean` (`9/9` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/9` 0-axiom, `2.77s`)
