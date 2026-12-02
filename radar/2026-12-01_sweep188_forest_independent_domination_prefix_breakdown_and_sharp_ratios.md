# Sweep #188 — Exact Forest Independent Domination Characterization, Prefix+Suffix Breakdown & Sharp Ratios (`arXiv:2611.06482`)

- **Source:** Amotz Bar-Noy, Omri Kosary, David Peleg, Dror Rawitz, *Computing Forest Degree Realizations with Minimum Cardinality Domination* (`arXiv:2611.06482`).
- **Contribution:** [`contributions/2026-12-01_forest-independent-domination-prefix-breakdown-and-sharp-ratios/NOTE.md`](../contributions/2026-12-01_forest-independent-domination-prefix-breakdown-and-sharp-ratios/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-212`
- **Headline results:**
  1. **Exact characterization & constructive $O(\omega_{\ge 2} n)$ realization for Forest Independent Domination $i^{\mathcal{F}}(d)$** (verified exhaustively across all 112 forestic sequences $n=4..10$ with 0 mismatches).
  2. **Complete breakdown of BOTH Prefix and Prefix+Suffix Lemmas:** Prefix Lemma fails at $n=6$ ($d=(3,3,1^4)$) with unbounded $\Theta(n)$ gap on double stars $i^{\mathcal{F}}=\min(a,b)$ vs $\gamma^{\mathcal{F}}=\tau^{\mathcal{F}}=\gamma_t^{\mathcal{F}}=\gamma_p^{\mathcal{F}}=2$; Prefix+Suffix fails minimally on trees at $n=16$, $d=(4,4,4,4,3,1^{11})$ ($i^{\mathcal{F}}=4 < 5$), and has gap 2 on $n=58$ ($i^{\mathcal{F}}=7 < 9$).
  3. **Sharp universal ratio theorems (tight on paths $P_n$):** $\tau^{\mathcal{F}} \le \gamma^{\mathcal{F}} + \lceil(\gamma^{\mathcal{F}}-\kappa)/2\rceil \le \lfloor\frac{3}{2}\gamma^{\mathcal{F}}\rfloor$ (tight on $P_{6r}$), $\tau_t^{\mathcal{F}} \le \lfloor\frac{4}{3}\gamma_t^{\mathcal{F}}\rfloor$ (tight on $P_{12r}$), and $\tau_p^{\mathcal{F}} \le \frac{4}{3}\gamma_p^{\mathcal{F}} + \frac{2}{3}$ (tight on $P_{12r+8}$, peak $3/2$ at $P_8$).
- **Verification:** Zero-float Python verifier (`AST 0/0/0`, `1.49s`, `SHA256-16: c57b4ee7ca977caa`, `OVERALL: ALL PASS`); Lean 4.36.0 `ForestDominationSharp.lean` (`7/7`, `0 Classical.choice`, `1` axiom-free).
