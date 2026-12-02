# Sweep #353 — Resolution of Uniform $r_v=1$ Counting Open Problem, Sharp $\Delta=2$ vs $\Delta=3$ Dichotomy, Exact Deficit-3 Gap Theorem, & Unique $K_n$ Extremality (`arXiv:2612.01611`)

- **Source:** Marek Gałązka & Hanna Wdowicka, *"Minimum certified dominating sets in subdivided corona graphs"*, `arXiv:2612.01611` (Dec 2026)
- **Contribution:** [`contributions/2026-12-02_certified_domination_subdivided_coronas_sharp/NOTE.md`](../contributions/2026-12-02_certified_domination_subdivided_coronas_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-381`
- **Highlights:**
  1. **Resolves the paper's explicit open problem (Section 5, p. 11):** For EVERY fixed uniform $r \ge 1$ ($b = r+1$), the $(r+1)$-leaf corona $H = Q \circ \overline{K_{r+1}}$ satisfies $\cer(G(H, \mathbf{r})) = (r^2+3r+1)|V(Q)|$ and $\mc(G(H, \mathbf{r})) = i(Q)$ identically via the vertex-cover bijection — proving `#P`-completeness & `#BIS`-hardness under parsimonious reductions for uniform $r_v \equiv 1$ (and all uniform $r \ge 1$).
  2. **Sharp Degree Dichotomy ($\Delta \le 2$ Linear Time vs $\Delta \le 3$ `#P`-Complete / `#BIS`-Hard):** Alternating-cycle leaf-saturated gadget $H_{\mathrm{sub}}(Q)$ ($|V|=4K-2|E_Q|$, $\nu_{\mathbf{2}}=3K-|E_Q|$, $\cer=7K-3|E_Q|$, $\mc=i(Q)$) is planar, bipartite, subcubic ($\Delta \le 3$), and uniform $r_v \equiv 1$.
  3. **Universal $2$-Approximation, Exact Deficit-3 Dichotomy, & Unique $K_n$ Extremality:** Proves $\nu_{\mathbf{b}} \le \min f_{\mathbf{b}} \le 2\nu_{\mathbf{b}}$ (all $\mathbf{b} \ge 1$), $\min f_{\mathbf{2}} = \nu_{\mathbf{2}}$ ($\nu_{\mathbf{2}} \le 2$) vs $\min f_{\mathbf{2}} \le 2\nu_{\mathbf{2}} - 3$ ($\nu_{\mathbf{2}} \ge 3$), universal additive gap $\le n - 3$ for all $n \ge 3$, and unique $K_n$ extremality for all $n \ge 4$.
  4. **Generalized $K_n$ ($\forall r \ge 1$, $\mc = \binom{n+1}{b+1}$) & Complete 5-Regime $K_{p,q}$ Count Classification.**
- **Verification:** Zero-float Python (`OVERALL: ALL PASS`, 1,099 exhaustive graphs $n=1\dots 5$, SHA-256 `4b40204036d40c6f`) + Lean 4.36.0 (`20/20`, `12.77s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1` axiom-free + `2` `[propext]`-only, **`1,400/1,400` milestone!**).
