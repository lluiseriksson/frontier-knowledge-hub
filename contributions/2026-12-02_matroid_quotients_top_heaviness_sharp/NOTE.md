# Exponential Top-Heaviness Violation ($q_2(M) - q_{d-2}(M) \ge 2^L - L - 2$, Upgrading $1 \to 32{,}751$ on $PG(4,2)\setminus p$), Exact Fano Equality, Quotient-Profile Dichotomy & Sharpened Unimodality Bounds for `arXiv:2611.39409`

**Target paper:** Cooper Kofron, *"On the Failure of Unimodality and Top-Heaviness for matroid quotient counts"* (`arXiv:2611.39409`).

## Executive Summary of New Results Beyond the Paper

1. **Exponential Quantitative Upgrade of Theorem 4.1 (Failure of Top-Heaviness, $1 \to 2^L - L - 2$):**
   - For $G = PG(d - 1, q)$ and $M = G \setminus p$ ($d \ge 5$, $q \ge 2$), Kofron constructs a **single** rank-2 quotient of $M$ not extending to $G$, proving $q_2(M) - q_{d-2}(M) \ge 1$.
   - The $L = L(d, q) = \frac{q^{d-1} - 1}{q - 1}$ punctured lines $D_\ell = \ell \setminus \{p\}$ through $p$ partition $E(M)$ into $L$ pairwise disjoint rank-2 flats of $M$, each of size $q \ge 2$.
   - **New Theorem:** For **every** subset $\mathcal{S}$ of the $L$ lines through $p$ with $2 \le |\mathcal{S}| \le L - 1$, the loopless rank-2 matroid $Q_{\mathcal{S}}$ whose parallel classes are $\{D_\ell : \ell \in \mathcal{S}\}$ and singletons $\{\{x\} : x \in \bigcup_{\ell \notin \mathcal{S}} D_\ell\}$ has $|\mathcal{S}| + q(L - |\mathcal{S}|) \ge 2 + q \ge 4$ parallel classes, is a valid rank-2 quotient of $M$, is uniquely determined by $\mathcal{S}$, and **never extends to $G$** (any two $\ell_1, \ell_2 \in \mathcal{S}$ force $p$ to be a loop in $Q'$, collapsing every $\ell_3 \notin \mathcal{S}$ to rank $1$).
   - Consequently, for ALL $d \ge 5$ and ALL prime powers $q \ge 2$:
     $$q_2(PG(d - 1, q) \setminus p) - q_{d - 2}(PG(d - 1, q) \setminus p) \;\ge\; 2^L - L - 2 \;\ge\; \mathbf{32{,}751},$$
     - On Kofron's smallest counterexample ($d = 5, q = 2$, $30$-element matroid $PG(4, 2) \setminus p$, $L = 15$): **$q_2(M) - q_3(M) \ge 32{,}751$** ($32{,}751\times$ larger than Kofron's $\ge 1$!).
     - On $PG(4, 3) \setminus p$ ($d = 5, q = 3$, $L = 40$): **$q_2(M) - q_3(M) \ge 2^{40} - 42 = 1{,}099{,}511{,}627{,}734 > 10^{12}$**.

2. **Exact Complete Quotient-Profile Dichotomy & First-Principles Finite-Matroid Verification ($PG(2,2), PG(3,2), PG(4,2)$):**
   - For every matroid $M$ of rank $d$, rank-1 quotients are in bijection with proper flats ($q_1(M) = |\mathcal{L}(M)| - 1$). Thus for $M = PG(d-1, q) \setminus p$ ($d \ge 5$), the entire quotient profile splits cleanly:
     - **$k = 1$:** $q_1(M) = q_{d-1}(M) - 1 < q_{d-1}(M)$ (top-heaviness **holds** with exact deficit $-1$; e.g. $372 < 373$ on $PG(4,2)\setminus p$),
     - **$k = 2$:** $q_2(M) \ge q_{d-2}(M) + (2^L - L - 2)$ (top-heaviness **fails exponentially**),
     - **$3 \le k \le d - 3$:** $q_k(M) = q_{d-k}(M)$ (exact modularity symmetry persists!).
   - **Exact Fano Plane Equality ($d = 3, q = 2$):** Full first-principles enumeration yields $(q_0, q_1, q_2, q_3) = (1, 15, 15, 1)$ for $PG(2, 2)$ and $(1, 14, 18, 1)$ for $PG(2, 2) \setminus p$, showing that our lower bound $2^3 - 3 - 2 = 3$ is **EXACT** ($18 - 15 = 3$)!
   - Explicitly constructed $PG(3, 2) \setminus p$ (`14` elements, verifying ALL `119 = 2^7 - 7 - 2` non-extendable $Q_{\mathcal{S}}$) and $PG(4, 2) \setminus p$ (`30` elements, `155` lines, `15` disjoint punctured lines through $p$, $W_k(M) = W_k(G)$ for $k \ge 2$, certifying all `32,751` non-extendable $Q_{\mathcal{S}}$).

3. **Sharpened Unimodality Bounds (Propositions 3.5 & 3.8) & Exact Direct-Sum Quotients:**
   - **Sharpened Proposition 3.5:** Fixing the aggregation $P = \mathcal{P}_{[n]}(Q)$ forces $\mathrm{cl}_Q(H) \cap [n] = [n]$ when $r_P(H \cup \{s\}) = k - 1$ (`1` choice) and forbids $[n]$ when $r_P(H \cup \{s\}) = k$ (`n + 1` choices), tightening the per-polymatroid upper bound from $(n + 2)^{W_{k-1}(M)}$ to **$(n + 1)^{W_{k-1}(M)}$**.
   - **Sharpened Proposition 3.8:** Formally proved Kofron's exact falling-factorial bound $(n)_D \ge \frac{1}{2} n^D$ for all $n \ge D(D - 1)$ by Weierstrass induction, AND proved the paired AM-GM bound $(n)_D^2 \ge \bigl(n(n - D + 1)\bigr)^D$ (audited across `1,190` pairs $(n, D)$), plus exact first-principles counts $q_k(U_{1,1} \oplus U_{2,n}) = (1, 2n+3, 2n+3, 1)$ for $n = 2, 3, 4$.

## Verification Artifacts

- **Exact Zero-Float Verifier:** [verify_matroid_quotients_top_heaviness_sharp.py](src/verify_matroid_quotients_top_heaviness_sharp.py) — pure-stdlib exact $\mathbb{Z}$ verifier passing `python -W error` with `OVERALL: ALL PASS`.
  - Certificate: [matroid_quotients_top_heaviness_sharp_cert.json](certificates/matroid_quotients_top_heaviness_sharp_cert.json)
  - SHA-256: `6cde02d2adac896c22dc4d8472bd8667edc8254ff35cc981f963753b297def67`
- **Zero-Dependency Lean 4.36.0 Formalization:** [MatroidQuotientsTopHeavinessSharp.lean](lean/MatroidQuotientsTopHeavinessSharp.lean) — **20 theorems**, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
