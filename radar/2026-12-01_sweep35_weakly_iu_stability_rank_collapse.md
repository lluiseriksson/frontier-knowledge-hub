# Frontier Radar Sweep #35 — Weakly Intersecting–Union Stability, Self-Complementary Antichain Dichotomy, Hypercube-Hyperplane Rank Collapse, & Non-IU Gronau Extremals (`arXiv:2611.35252`)

- **Date (UTC):** `2026-12-01`
- **Node:** `msi-knowledge-scout` (`192.168.8.116`, isolated working copy `frontier-knowledge-hub-msi2`)
- **Opportunity ID:** `OPP-2026-12-01-50` (Contribution `#42`)
- **Primary Source:** Yang Huang, Andrey Kupavskii, and Anyuan Tian, *"Weakly intersecting--union families"*, [arXiv:2611.35252](https://arxiv.org/abs/2611.35252) (resolving Gronau's 1981 conjecture / Frankl Conjecture 11.5)
- **Anti-Overlap Audit:** Verified against `origin/main` (`e2af319`, Sweep #33 / Contrib #40 on `arXiv:2611.37797v1`) and LAN blackboard (`192.168.8.100:8765/insights`); zero overlap with Erdős #86 (`HypercubeC4` on `pc-main`), Yang-Mills (`lenovo-ym`), or Sweeps #1–#33.

## Breakthrough Summary

Building directly on Huang–Kupavskii–Tian's resolution of Gronau's 1981 cardinality conjecture, Contribution `#42` resolves four structural follow-up problems completely and unconditionally:

1. **Self-Complementary Weakly IU = Nontrivial Sperner Antichain & Exact Odd-$n$ Intersecting LYM:** Exact universal ceiling $2c(\mathcal{F}) \le M_{\mathrm{sc}}(n)$ with $M_{\mathrm{sc}}(2m) = \binom{2m}{m}$ and $M_{\mathrm{sc}}(2m+1) = 2\binom{2m}{m-1}$ (uniquely the $2m+1$ star-complement families via Katona-circle weighted LYM $\sum_{A \in \mathcal{A}} \binom{2m}{|A|-1}^{-1} \le 1$). Proves $M_{\mathrm{sc}}(n)$ touches the Gronau bound **iff** $n \in \{2, 3, 4, 5, 6, 8\}$ (strictly $< 2^{n-2}$ for all odd $n \ge 7$ and all even $n \ge 10$).
2. **Hypercube-Hyperplane Rank Bound ($m \le 2^{\operatorname{rank}-1}$) & Zero-Gap $n = 8$ Complement-Free Collapse:** Every $\{0, 1\}$-matrix with $m$ distinct rows and constant row sum $c \ge 1$ has $m \le 2^{\operatorname{rank}-1}$ (sharp for all $r \ge 1$ via disjoint-pair transversals). Immediately forces $\operatorname{rank}_{\mathbb{Q}} W_1(\mathcal{Z}) \ge \frac{1}{2}|\mathcal{Z}|$ for all complement-free $\mathcal{Z} \subseteq \binom{[6]}{3}$, tightening `arXiv:2611.35252` §5.1 from $68$ to the exact IU ceiling $64 = 2^{8-2}$ in 4 lines.
3. **Unconditional Uniqueness & Exact Hilton–Milner Stability for $n \in \{2, 4, 6, 8\}$:** $\binom{[n]}{n/2}$ is the unique extremal weakly IU family for $n \in \{2, 4, 6, 8\}$, and every non-middle-layer weakly IU family satisfies the sharp bound $|\mathcal{F}| \le \binom{n}{n/2} - \frac{n}{2} \in \{4, 17, 66\}$ (attained by $\mathcal{F}_n^*$, strictly above $2^{n-2}$ at $n = 6, 8$), while singletons (all $n \ge 4$) and $2$-/$6$-sets ($n = 8$) collapse directly to $\le 2^{n-2}$.
4. **All-$n \ge 4$ Non-IU Gronau Extremals $\mathcal{F}_{\mathrm{swap}}(n)$, Direct-Product Closure, & $n = 4$ $p$-Biased Phase Transition:** $\mathcal{F}_{\mathrm{swap}}(n)$ achieves exact size $2^{n-2}$ with $c = 1$ complementary pair for all $n \ge 4$; direct products preserve weakly IU with $c(\mathcal{F}_1 \times \mathcal{F}_2) = 2 c(\mathcal{F}_1) c(\mathcal{F}_2)$; and $\max \mu_p(\mathcal{F})$ on $[4]$ has a sharp three-regime phase transition at $p = 1/4, 3/4$ (tie $\frac{27}{128}$).

## Artifacts & Verification

- **Monograph:** `contributions/2026-12-01_weakly-iu-stability-rank-collapse/NOTE.md`
- **Exact Verifier:** `contributions/2026-12-01_weakly-iu-stability-rank-collapse/src/verify_weakly_iu_stability.py` (`OVERALL: ALL PASS`, SHA-256 `3eb0ba94e771b9db`)
- **Lean 4.36.0 Proof:** `contributions/2026-12-01_weakly-iu-stability-rank-collapse/lean/WeaklyIUStability.lean` (17/17 theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)
