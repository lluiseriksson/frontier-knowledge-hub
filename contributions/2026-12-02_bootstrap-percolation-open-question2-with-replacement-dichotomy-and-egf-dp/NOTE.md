# Wave BJ-2: Resolution of Open Question #2 (With-Replacement Complexity Dichotomies) for Bootstrap Percolation (`arXiv:2612.02322`)

- **Original Paper:** Rocco Ascone, Pedro Montealegre, Martín Ríos-Wilson, *Is Probability Harder than Possibility? Complexity Dichotomies in Bootstrap Percolation*, `arXiv:2612.02322` (2026).
- **Attribution & Provenance:** All original model definitions, the without-replacement `Posi-Boot` / `Prob-Boot` dichotomies (`th:Delta4-theta2_NPhard`, `cor:uniform-NP_hardness`, `cor:majority-five_NPhard`, `lem:modular-extraction`, `thm:or-degree-three`, `lem:gatopred`, `thm:threshold_fp`), Example 1, and the open problem on uniform sampling with replacement (Section 6, Discussion) belong strictly to Ascone, Montealegre, and Ríos-Wilson (`arXiv:2612.02322`). The extensions, polynomial-time Poisson-EGF tree-DP algorithm, with-replacement inclusion-exclusion proof, and algebraic obstruction analysis below are our independent verified contributions.

## Executive Summary of New Verified Results

In Section 6 (Discussion), Ascone, Montealegre, and Ríos-Wilson ask whether their complexity dichotomies remain valid when nodes are sampled uniformly at random **with replacement** ($\sigma \in V^t$) rather than injectively without replacement. We resolve this across all regimes:

1. **Exact Decision Equivalence & Parsimonious Transfer for $\theta \ge 2$ and Majority (Theorem 1):**
   Because bootstrap percolation is monotone (updating an already-infected vertex or a vertex with $< \theta(u)$ infected neighbors is a strict no-op), any with-replacement sequence $\sigma \in V^t$ infecting $v$ compresses to an injective infecting subsequence of length $\le \min(t, n)$. Thus for all $t \le n$, `Posi-Boot` with replacement is identical as a language to `Posi-Boot` without replacement (and for $t > n$, equivalent to $t = n$), preserving `Posi-Boot-1 ∈ P`, `NP`-completeness of `Posi-Boot-theta` ($\theta \ge 2$, $\Delta \le \theta + 2$), and `NP`-completeness of `Posi-Boot-maj` ($\Delta \le 5$). At the minimum infection horizon $t_{\min}$, zero repetitions are possible, so $|\mathrm{Good}^{\mathrm{repl}}(t_{\min})| = |\mathrm{Good}^{\mathrm{inj}}(t_{\min})|$ identically, transferring `#P`-completeness of `Prob-Boot-theta` ($\theta \ge 2$, $\Delta \le \theta + 2$) and `Prob-Boot-maj` ($\Delta \le 5$) directly to with-replacement updates.

2. **Exact Polynomial-Time Poisson-EGF Tree-DP Algorithm for Freezing Threshold Rules $d_G(u) \le \theta(u) + 1$ WITH Replacement (Theorems 2–3, Extending `thm:threshold_fp`):**
   - **Inclusion-Exclusion Preservation Despite Multiple Updates of $v$:** Although a with-replacement sequence $\sigma \in V^t$ may update the target $v$ multiple times, if $\sigma \in \mathcal{E}_{w_1}^{\mathrm{repl}} \cap \mathcal{E}_{w_2}^{\mathrm{repl}}$ ($w_1 \ne w_2$) via indices $s_1, s_2$ with $\sigma(s_1) = \sigma(s_2) = v$, then $s = \max(s_1, s_2)$ satisfies $\sigma(s) = v$ and completes *all* branches before $s$. Hence $\mathcal{E}_{w_1}^{\mathrm{repl}} \cap \mathcal{E}_{w_2}^{\mathrm{repl}} = \mathcal{E}^{*, \mathrm{repl}}$ holds identically, preserving Lemma `lem:gatopred`'s formula:
     $$|\mathrm{Good}^{\mathrm{repl}}(G, \theta, x, v, t)| = \sum_{w \in N_G(v)} \alpha^{\mathrm{repl}}(T_{-w}, v, t) - (d_G(v) - 1)\,\alpha^{\mathrm{repl}}(T^*, v, t).$$
   - **Exact Polynomial-Time Poissonization / EGF Tree DP:** Under independent rate-1 Poisson clocks on $V$, disjoint subtrees of $T$ evolve independently, so the infection CDF $F_u(y) = \Pr[\tau(u) \le y]$ satisfies $F_u'(y) + F_u(y) = \prod_{w \in \mathrm{ch}(u)} F_w(y)$, $F_u(0) = 0$. In the finite basis $\{(y^r / r!) e^{-j y}\}_{0 \le j, r \le |T|}$, $F_v(y)$ has at most $(|T| + 1)^2$ exact rational coefficients of polynomial bit-length $O(|T|^2 \log |T|)$, and exact de-Poissonization recovers
     $$\alpha^{\mathrm{repl}}(T, v, t) = t! [y^t]\big(e^{n y} F_v(y)\big) = \sum_{j, r \le t} c_{v,j,r} \binom{t}{r} (n - j)^{t - r}$$
     in exact polynomial time!

3. **Sharp Algebraic Obstruction to Lemma `lem:modular-extraction` at $\theta = 1$ WITH Replacement (Theorem 5):**
   On the authors' own Example 1 ($G$ on $\{s, a, b, v\}$ with paths $P_1 = s$-$b$-$v$ and $P_2 = s$-$a$-$b$-$v$), the union $B^{(p)} \setminus \{s\}$ has $K = 4p - 1$ vertices. Under injective updates, $\binom{4p}{4p-1} = 4p \equiv 0 \pmod p$ kills the intersection. Under with-replacement updates at $l = 4$, repeating the shared junction vertex $b$ once shifts the support from $4p - 1$ to $4p$, producing a **universal nonzero intersection residue $\equiv \binom{3p}{p} \equiv 3 \pmod p$** (verified exactly for $p \in \{5, 7, 11, 13\}$), pinpointing why a genuinely new `#P`-reduction is needed for $\theta = 1$ with replacement.

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_bootstrap_with_replacement_dichotomy.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `BootstrapWithReplacementDichotomy.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` ZERO-AXIOM kernel certificates).
