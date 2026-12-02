# Sweep #219: Pre-Nucleolus Equivalence, Lowest-Terms Divisibility Collapse & Sharp Newton–Dinkelbach Bounds for Matroid Covering Games (`arXiv:2611.41094`)

- **Date (UTC):** 2026-12-02
- **Target Paper:** Pengfei Liu, Han Xiao, Qizhi Fang, *"Prime Partitions of Matroids and Matroid Covering Games"* (`arXiv:2611.41094`)
- **Contribution:** `#197` (`contributions/2026-12-02_matroid_covering_nucleolus_sharp/NOTE.md`)
- **Opportunity ID:** `OPP-2026-12-02-243`
- **Key Breakthroughs:**
  1. Proves unconditionally that **Pre-Nucleolus $\equiv$ Nucleolus** ($\mathcal{PL}_1 = X_1 = F(a^*)$, $\eta^{\mathrm{pre}} = \eta$) for EVERY loopless matroid covering game — even when the core is empty — showing the paper's $x \ge 0$ constraint is redundant (verified via exact cutting-plane rational LP over all $2^n$ coalitions on `10` matroids up to $n=11$).
  2. Sharpens $|Q| \ge a^*$ to **lowest-terms divisibility** $p \mid |Q|$ and $|Q| \ge p = q a_f$ (up to $q\times$ tighter), giving $\ell \le \lfloor |W|/p \rfloor$, strict IR cap $x_Q \le a^*/p < 1$ for $q \ge 2$, and sharp nucleolus peak cap $\eta_{\max} \le \frac{2 a^*}{p(\ell+1)}$.
  3. Replaces the paper's $O(n^2)$ Farey-grid search with **exact Newton–Dinkelbach** ($\le r(N)$ iterations via strict rank descent, with explicit exact-$r(N)$ worst-case sharpness family) and cuts base support from $2n$ to $n - c(\mathcal{M}) + 1$.
  4. Proves exact empty-core least-core deficit bounds $-1 < -\frac{(a^*-1)(q-1)}{q(a^*-1)+1} \le \varepsilon_1 \le -\frac{a^*-1}{q a^* - 1} < 0$ (`5,771` exact triples).
- **Verification:** `verify_matroid_covering_nucleolus_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `673f01e0eecc2668a51819f090537b66cbcb66afafe3d42073a06e8ea84ab594`); `MatroidCoveringNucleolusSharp.lean` (`14/14` theorems, `2/14` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2.47s`).
