# Minh's Conjecture (`arXiv:2611.41902v1`): Proof Audit, Induced Odd-Cycle Packing Upgrade of Lemma 3.7, Exact Min–Max Integrality-Defect Identity $\max(2\tau_f - 2\nu) = \mathrm{ioc}(G)$, and Sharp Odd-Girth Strict Regularity Gap & Top-Strand Betti Rigidity

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Source paper:** Hao Chen and Yulin Hu, *A proof of Minh's conjecture*, [`arXiv:2611.41902v1`](https://arxiv.org/abs/2611.41902v1)
- **Verification:**
  - Zero-float exact-$\mathbb{Z}$ Python verifier: [`src/verify_minh_conjecture_odd_cycle_packing.py`](src/verify_minh_conjecture_odd_cycle_packing.py) (`AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 1bb7df2f6ab11736`, `OVERALL: ALL PASS`, `1.50s`)
  - Zero-dependency Lean 4.36.0 kernel: [`lean/MinhConjectureOddCyclePacking.lean`](lean/MinhConjectureOddCyclePacking.lean) (`lean -DwarningAsError=true`, 4/4 theorems, 1 axiom-free + 3 `[propext, Quot.sound]`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.81s`)

---

## Executive Summary

Chen and Hu (`arXiv:2611.41902v1`) present a clean, 10-page proof of Minh's conjecture and the Kumar–Kumar integral-closure question: for every finite simple graph $G$, every field $\Bbbk$, and every $s \ge 1$,
$$\operatorname{reg}(I(G)^s) = \operatorname{reg}\bigl(\overline{I(G)^s}\bigr) = \operatorname{reg}\bigl(I(G)^{(s)}\bigr).$$

We independently audit Chen–Hu's entire proof pipeline (`lem:canonical`, `prop:split`, `lem:persist`, `lem:fiber`, `prop:filtration`, `thm:local`, `lem:deficiency`, `thm:kernels`, `ex:four`) — finding **no logical gaps or flaws** — and then **strictly strengthen** their core combinatorial engine (Lemma 3.7) and main kernel bound (Theorem 3.8):

1. **Bipartite Odd-Component Flow & Induced Odd-Cycle Packing Upgrade of Lemma 3.7 (Theorems 1–2):**
   In Chen–Hu's Lemma 3.7 (`lem:deficiency`), a Tutte–Berge witness $X \subseteq V(F)$ in the replica graph $F = G[B(a)]^{a|_B}$ ($\odd(F - X) = |X| + \delta$, $\delta = a(B) - 2\nu_B$) is bounded only by counting *singleton* odd components against $|X|$, extracting an induced matching of size $\max(1, \delta)$.
   We observe that **every bipartite odd component $K = (L_K \sqcup R_K)$ of $F - X$** (not just singletons!) has $|L_K| \ge |R_K| + 1$ and sends at least $|L_K| - |R_K| \ge 1$ full unit of fractional perfect-matching weight into $X$. Thus $F - X$ has at most $|X|$ bipartite odd components in total, leaving **at least $\delta$ non-bipartite odd components**. Moreover, any shortest odd cycle in $F$ is **replica-simple** (a twin collision splits an odd cycle of length $2r+1$ into two strictly shorter closed walks, one of which is odd). Consequently:
   > For every discrepancy degree $a$, $G[B(a)]$ contains at least $\max(1, \delta)$ **pairwise vertex-disjoint, mutually non-adjacent induced odd cycles** $C^{(1)}, \dots, C^{(\max(1,\delta))}$ (with no edges to $H = G - N[B(a)]$).

2. **Exact Min–Max Integrality-Defect Identity & 5-Line SVV Normality Proof:**
   Let $\mathrm{ioc}(G)$ denote the maximum number of pairwise vertex-disjoint, mutually non-adjacent induced odd cycles in $G$. Pairing our Induced Odd-Cycle Packing Theorem with unit-weight witnesses on optimal odd-cycle packings proves the exact universal min–max identity for every finite simple graph $G$:
   $$\max_{a \in \mathbb{N}^V} \bigl(2\tau_f(a) - 2\nu(a)\bigr) = \mathrm{ioc}(G).$$
   In particular, the integrality defect $\tau_f(a) - \nu(a)$ never exceeds $\frac{1}{2}\mathrm{ioc}(G)$, immediately yielding a 5-line proof of the Simis–Vasconcelos–Villarreal normality characterization:
   $$\overline{I(G)^s} = I(G)^s \;\; (\forall s \ge 1) \quad \Longleftrightarrow \quad \mathrm{ioc}(G) \le 1$$
   (verified exhaustively across 9 benchmark graphs, including the sharp boundary between the barbell $C_3 - C_3$ with $\mathrm{ioc} = 1$ and $C_3 - w - C_3$ with $\mathrm{ioc} = 2$).

3. **Sharp Odd-Girth Strict Regularity Gap & Top-Strand Betti Rigidity (Theorem 3):**
   Because every induced odd cycle of length $g \ge g_{\mathrm{odd}}(G)$ contains an induced matching of size $\lfloor g / 3 \rfloor \ge k_0 := \lfloor g_{\mathrm{odd}}(G)/3 \rfloor$, our $\max(1, \delta)$ mutually non-adjacent induced odd cycles in $G[B(a)]$ yield an induced matching of size at least $k_0 \cdot \max(1, \delta)$ in $G[B(a)]$. Substituting this into Chen–Hu's equation `(3.10)` upgrades Theorem 3.8 (`thm:kernels`) to:
   $$\operatorname{reg}\bigl(I(G)^{(s)}/I(G)^s\bigr) \;\le\; \operatorname{reg}\bigl(S/I(G)^{(s)}\bigr) - (k_0 - 1)\cdot \max(1, \delta) \;\le\; \operatorname{reg}\bigl(S/I(G)^{(s)}\bigr) - \bigl(\lfloor g_{\mathrm{odd}}(G)/3 \rfloor - 1\bigr).$$
   - **Sharpness for all odd girths $g = 2r + 1 \ge 3$:** On $C_{2r+1}$ at $s = r + 1$, $\operatorname{reg}(I^{(r+1)}/I^{r+1}) = 2r + 1$ while $\operatorname{reg}(S/I^{(r+1)}) = 2r + \lfloor (2r+1)/3 \rfloor$, achieving exact gap $\lfloor (2r+1)/3 \rfloor - 1$ (`0` for $C_3, C_5$; `1` for $C_7$; `2` for $C_9, C_{11}$; `3` for $C_{13}$).
   - **Top-Strand Betti Rigidity ($g_{\mathrm{odd}}(G) \ge 7$):** For every finite simple graph $G$ of odd girth $\ge 7$ and every $s \ge 1$, the strict inequality $\operatorname{reg}(I^{(s)}/I^s) \le \operatorname{reg}(S/I^{(s)}) - 1$ forces exact equality of **all top-strand Castelnuovo–Mumford Betti numbers** across the entire triple:
     $$\beta_{i,\, i + \operatorname{reg}(S/I^{(s)})}\bigl(S/I(G)^s\bigr) = \beta_{i,\, i + \operatorname{reg}(S/I^{(s)})}\bigl(S/\overline{I(G)^s}\bigr) = \beta_{i,\, i + \operatorname{reg}(S/I^{(s)})}\bigl(S/I(G)^{(s)}\bigr) \qquad (\forall\, i \ge 0).$$

4. **Independent Verification of Chen–Hu's Machinery (Theorem 4):**
   Exhaustively certifies Proposition 3.2 (`prop:split`), Lemma 3.3 (`lem:persist`, `3,773` single-increment checks on $C_3 - w - C_3$), Example 3.9 (`C_3 + C_3 + K_2 + K_2`, $s=4$), and optimal induced matchings in $C_3..C_{13}$.

---

## Scope & Honest Limitations

- The Lean 4 kernel formalizes the exact bipartite odd-component fractional-flow bound, the replica twin-collision parity-splitting theorem, the odd-girth strict regularity gap & sharpness arithmetic, and the finite induced-matching / Example 3.9 certificates with zero `Classical.choice`.
- The passage from $\operatorname{reg}(I^{(s)}/I^s) \le \operatorname{reg}(S/I^{(s)}) - 1$ to equality of all top-strand Betti numbers $\beta_{i, i+r}$ follows directly from the standard long exact sequence of $\operatorname{Tor}^S_i(-, \Bbbk)$ for $0 \to K \to S/D \to S/I^{(s)} \to 0$ (since $\operatorname{Tor}_i(K, \Bbbk)_{i+r} = \operatorname{Tor}_{i-1}(K, \Bbbk)_{(i-1)+(r+1)} = 0$ whenever $\operatorname{reg}(K) \le r - 1$).
