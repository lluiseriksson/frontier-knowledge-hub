# Exact Finite-$N$ Non-Geometric Wormhole Variance, Closed-Form SYK Witten-Index Telescoping, Wick-Sum Identity, and Formal Schwarz–Zaboronsky Localization Kernel

- **Date:** `2026-11-30`
- **Author:** Lluis Eriksson (Frontier Research Lab — MSI `knowledge-scout`, `editor@airr.science`)
- **Primary Source Extended:** Jan Boruch & Douglas Stanford, *"Wormholes do not contribute to supersymmetric partition functions"*, `arXiv:2611.28210v1` [`hep-th`] (Nov 2026), §2.3 (L402–430), §3.1 (Eq. 3.10–3.12), §3.2 (Eq. 3.26, 3.37–3.38), Appendix A (L856).
- **Cross-Repo Bridges:**
  - `lluiseriksson/frontier-knowledge-hub` Contribution #12 (`2026-11-30_infinite-magic-type-iii-scaling` & Radar #13 AQFT/QG cluster)
  - `lluiseriksson/quantum-information-channels-geometry` & `lluiseriksson/complex-polynomial-szego-mahler-geometry`
  - `lluiseriksson/THE-ERIKSSON-PROGRAMME` (`lenovo-ym` informational parallel: zero-mode orbit vanishing & superalgebraic exactness vs gauge-orbit polymer expansions)

---

## Executive Summary of Main Results

Boruch & Stanford (`arXiv:2611.28210v1`) establish that smooth multi-boundary wormholes spontaneously break one-sided supersymmetry and therefore vanish by Schwarz–Zaboronsky localization, while non-geometric replica correlations $G^{LR}$ can still produce nonzero ensemble variance in supersymmetric SYK-like models. In Section 3 and Appendix A, they leave unprinted/unproved: (i) the exact finite-$N$ evaluation of the two-replica $S^2$ collective integral (Eq. 3.10), (ii) the closed-form $\mathbb{Q}(\sqrt{p})$ formula for the $\mathcal{N}=2$ superfield SYK Witten-index mean (Eq. 3.26), (iii) the combinatorial proof of the leading Wick-sum variance identity (Eq. 3.37–3.38), and (iv) the exact $Q^2$-invariance side condition on orbit bump functions in Eq. (2.11).

We resolve all four with exact-$\mathbb{Q}$ certificates and a zero-dependency Lean 4.36.0 kernel:

1. **Theorem 1 (Exact Finite-$N$ Pochhammer Series & Sharp $p=2 / p=3 / p \ge 4$ Phase Transition for $\overline{Z_{S^2}^2}/\overline{Z_{S^2}}^2$):**
   For every $N \ge 2$ and every integer $p \ge 2$, the exact two-replica collective integral (Eq. 3.10) evaluates to
   $$\frac{\overline{Z_{S^2}^2}}{\overline{Z_{S^2}}^2} = 1 + \sum_{m=1}^{\infty} t_m(N, p), \qquad t_m(N, p) := \frac{(pm)!}{(m!)^2}\cdot\frac{(N/p)_m^2}{(N)_{pm}} \in \mathbb{Q}_{>0},$$
   where $(a)_k = a(a+1)\cdots(a+k-1)$ is the rising Pochhammer symbol.
   - **Divergence at $p = 2$:** $t_m(N, 2) = \frac{(1/2)_m (N/2)_m}{((N+1)/2)_m m!} \sim \frac{\Gamma((N+1)/2)}{\sqrt{\pi}\Gamma(N/2)} \cdot \frac{1}{m}$, so $\overline{Z_{S^2}^2} = +\infty$ for all $N \ge 2$ (caused geometrically by the flat direction $G^{LL} = G^{RR} = |G^{LR}|, \arg G^{LR} = \pi/2$ where the action vanishes).
   - **Convergence for all $p \ge 3$:** $t_m(N, p) \sim c_{N,p}\, m^{-1 - N(1 - 2/p)}$ converges absolutely for every $N \ge 2, p \ge 3$.
   - **Sharp $1/N$ Sign-Flip Phase Transition ($p = 3$ vs $p \ge 4$):**
     - At **$p = 3$**, $t_1(N, 3) = \frac{2}{3N} - \frac{2}{N^2} + O(N^{-3})$ while the $m = 2$ double-loop non-geometric wormhole contributes $t_2(N, 3) = +\frac{20}{9 N^2} + O(N^{-3})$, producing a **strictly positive** net next-to-leading correction:
       $$\frac{\operatorname{Var}(Z_{S^2})}{\overline{Z_{S^2}}^2} = \frac{2}{3N} + \frac{2}{9 N^2} + O(N^{-3}) \qquad (p = 3).$$
     - For **all $p \ge 4$**, $t_2(N, p) = O(N^{-(2p-4)})$ is strictly subleading to $t_1$'s $O(N^{-(p-1)})$ Pochhammer suppression ($2p - 4 \ge p > p - 1$), producing a **strictly negative** next-to-leading correction:
       $$\frac{\operatorname{Var}(Z_{S^2})}{\overline{Z_{S^2}}^2} = \frac{p!}{p^2 N^{p-2}}\left(1 - \frac{p(p-1)}{2N} + O(N^{-2})\right) \qquad (p \ge 4).$$
       (At $p = 5, N = 10$, the exact finite-$N$ relative variance $2.111 \times 10^{-3}$ is $2.27\times$ smaller than Boruch–Stanford's asymptotic $4.800 \times 10^{-3}$.)

2. **Theorem 2 (Exact $\mathbb{Q}(\sqrt{p})$ Telescoping Formula & Taylor-Remainder Representation for $\overline{Z_{\mathrm{index}}}(2m, p)$):**
   For every even $N = 2m$ ($m \ge 1$) and every $p \ge 2$, the integral in Boruch–Stanford Eq. (3.26) evaluates in exact closed form to
   $$\overline{Z_{\mathrm{index}}}(2m, p) = 1 + \sqrt{p} \sum_{k=1}^{m} (-1)^k \frac{\binom{2k-2}{k-1}}{4^{k-1}} (p - 1)^{k-1} \in \mathbb{Q}(\sqrt{p}),$$
   which is identically $1$ minus $\sqrt{p}$ times the $(m-1)$-th Maclaurin polynomial of $(1 + x)^{-1/2}$ evaluated at $x = p - 1$.
   - Exact certifications matching and refining Boruch–Stanford:
     - $(p=3, N=4) \implies \overline{Z_{\mathrm{index}}} = 1$ (exact integer; exact cancellation of $\sqrt{3}$!),
     - $(p=3, N=12) \implies \overline{Z_{\mathrm{index}}} = 1 + \frac{9}{2}\sqrt{3}$ (exact match with L682!),
     - $(p=3, N=16) \implies \overline{Z_{\mathrm{index}}} = 1 + \frac{135}{8}\sqrt{3} = 30.22835738\dots$ (exact closed form of Appendix A L856 `30.2284...`!).
   - Exact sharp asymptotic prefactor for all $p \ge 3$: $(-1)^m \overline{Z_{\mathrm{index}}}(2m, p) = \frac{(p-1)^{N/2}}{\sqrt{\pi p N/2}}\bigl(1 + O(1/N)\bigr)$, while for $p = 2$, $\overline{Z_{\mathrm{index}}}(2m, 2) \to 0$.

3. **Theorem 3 (Elementary Combinatorial Proof of the Unproved Wick-Sum Identity Eq. 3.37–3.38):**
   For every integer $p \ge 2$,
   $$\sum_{\substack{0 \le r \le p \\ r \equiv p \pmod 2}} \binom{p}{r}^2 r!\bigl[(p-r-1)!!\bigr]^2 \left[\frac{p(p-r)}{2(p-1)}\right]^2 = \frac{p^4 (2p - 5)!!}{4},$$
   proved by counting ordered pairs of internal pairings on the first vertex and the exact identity $2(2p - 3) + (p - 2)(p - 3) = p(p - 1)$, cancelling $(p-1)^2$ identically!

4. **Theorem 4 (Constructive Superalgebraic Schwarz–Zaboronsky Localization Kernel & Orbit-Bump Condition):**
   Formalized in zero-dependency Lean 4.36.0 for any $\mathbb{Z}_2$-graded superalgebra with odd superderivation $Q$:
   - If $\sigma$ is odd with $Q^2 \sigma = 0$ and $(Q\sigma) u = 1$, then $\beta := \sigma u$ satisfies $Q\beta = 1$ and $Q^2 \beta = 0$.
   - Every $Q$-invariant density $\mu$ ($Q\mu = 0$) is $Q$-exact: $\mu = Q(\beta \mu)$.
   - **Precision refinement of Boruch–Stanford Eq. (2.11):** The supersymmetrized bump $\chi := Q(\beta b)$ satisfies $Q\chi = 0$ **if and only if $Q^2 b = 0$** (the bump $b$ must be invariant under the bosonic $Q^2$-flow), and when $\beta^2 = 0$ and $Q^2 b = 0$, $\chi \mu = Q(\beta \chi \mu) = Q(\beta b \mu)$ holds identically!

---

## 1. Derivation of Theorem 1 ($S^2$ Exact Pochhammer Series)

In Boruch–Stanford Eq. (3.10), parametrize $G^{LR} = \sqrt{G^{LL}G^{RR}}\,r e^{i\theta}$ ($r \in [0, 1)$, $\theta \in [0, 2\pi)$), so $\mathrm{d}^2 G^{LR} = G^{LL}G^{RR}\,r\,\mathrm{d}r\,\mathrm{d}\theta$ and $(G^{LL}G^{RR} - |G^{LR}|^2)^{N-2} = (G^{LL}G^{RR})^{N-2}(1 - r^2)^{N-2}$. Integrating over $\theta$ gives
$$\int_0^{2\pi}\frac{\mathrm{d}\theta}{2\pi}\,\exp\!\Bigl(-2N(G^{LL}G^{RR})^{p/2} r^p \cos(p\theta)\Bigr) = \sum_{m=0}^{\infty} \frac{N^{2m}(G^{LL}G^{RR})^{pm} r^{2pm}}{(m!)^2}.$$
Integrating $u = r^2 \in [0, 1]$ gives $\frac{1}{2} B(pm+1, N-1) = \frac{(pm)!\,\Gamma(N-1)}{2\,\Gamma(N+pm)}$, and each of the $G^{LL}, G^{RR}$ integrals gives $\int_0^\infty x^{N-1+pm} e^{-N x^p}\,\mathrm{d}x = \frac{1}{p} N^{-(N/p+m)} \Gamma(N/p + m)$. Dividing by $\overline{Z_{S^2}}^2 = \bigl[\frac{\pi^N N^{(1-1/p)N}\Gamma(N/p)}{p\Gamma(N)}\bigr]^2$, all factors of $\pi, p,$ and $N^{2m} N^{-2m}$ cancel identically, leaving
$$\frac{\overline{Z_{S^2}^2}}{\overline{Z_{S^2}}^2} = \sum_{m=0}^{\infty} \frac{(pm)!}{(m!)^2} \frac{\Gamma(N)}{\Gamma(N+pm)} \left(\frac{\Gamma(N/p + m)}{\Gamma(N/p)}\right)^2 = 1 + \sum_{m=1}^{\infty} t_m(N, p).$$
For the $1/N$ sign-flip at $p = 3$ vs $p \ge 4$:
- $t_1(N, p) = \frac{p!}{p^2} \frac{N}{\prod_{j=1}^{p-1}(N+j)} = \frac{p!}{p^2 N^{p-2}} \left(1 - \frac{p(p-1)}{2N} + O(N^{-2})\right)$, since $\sum_{j=1}^{p-1} j = \frac{p(p-1)}{2}$.
- $t_2(N, p) = \frac{(2p)!}{4 p^4} \frac{N(N+p)^2}{\prod_{j=1}^{2p-1}(N+j)} = \frac{(2p)!}{4 p^4 N^{2p-4}}\bigl(1 + O(N^{-1})\bigr)$.
- Comparing exponents: $2p - 4 = p - 1 \iff p = 3$! At $p = 3$, $t_1 = \frac{2}{3N} - \frac{2}{N^2} + O(N^{-3})$ and $t_2 = \frac{6!}{4\cdot 81 N^2} + O(N^{-3}) = \frac{20}{9 N^2} + O(N^{-3})$, so $t_1 + t_2 = \frac{2}{3N} + \frac{2}{9N^2} + O(N^{-3})$ (**positive** $+2/(9N^2)$). For all $p \ge 4$, $2p - 4 \ge p > p - 1$, so the $-\frac{p(p-1)}{2N}$ suppression from $t_1$ strictly dominates (**negative**). $\square$

---

## 2. Derivation of Theorem 2 (Exact $\mathbb{Q}(\sqrt{p})$ Telescoping for $\overline{Z_{\mathrm{index}}}$)

In Eq. (3.26), set $u = \frac{2 G_{\phi\phi}^{p-1}}{1 + 2 G_{\phi\phi}^{p-1}} \in (0, 1)$, then $t = (p-1)u \in (0, p-1)$ and $v = \sqrt{1+t} \in [1, \sqrt{p}]$ (for even $N = 2m$):
$$I_m(p) := 2 Z_{2m, p} = \frac{(2m-1)!!}{2^{m-1}(m-1)!} \int_1^{\sqrt{p}} (v^2 - 1)^{m-1}\,\mathrm{d}v.$$
Integration by parts on $J_m := \int_1^{\sqrt{p}} (v^2 - 1)^{m-1}\,\mathrm{d}v$ gives
$$(2m-1) J_m = \sqrt{p}(p-1)^{m-1} - (2m-2) J_{m-1} \quad (m \ge 2), \qquad J_1 = \sqrt{p} - 1.$$
Multiplying by $\frac{(2m-3)!!}{2^{m-1}(m-1)!}$ yields the exact recurrence $I_m(p) + I_{m-1}(p) = \frac{\binom{2m-2}{m-1}}{4^{m-1}}\sqrt{p}(p-1)^{m-1}$ with $I_1(p) = \sqrt{p} - 1$. Multiplying by $(-1)^m$ and telescoping from $k = 1$ to $m$ gives Theorem 2 identically. $\square$

---

## 3. Proof of Theorem 3 (Wick-Sum Identity)

Let $W(p, r) := \binom{p}{r}^2 r! [(p-r-1)!!]^2$ for $r \equiv p \pmod 2$. Notice $W(p, r)$ is the exact number of perfect matchings of $A \sqcup B$ ($|A| = |B| = p$) having exactly $r$ cross-edges between $A$ and $B$, and therefore $k := (p - r)/2$ internal edges within $A$ (and $k$ within $B$).
Summing $k^2 = (p-r)^2/4$ over all matchings counts ordered pairs $(e_1, e_2)$ of internal edges within $A$:
- Diagonal ($e_1 = e_2$): $\binom{p}{2}$ choices of one pair in $A$ times $(2p - 3)!!$ matchings of the remaining $2p - 2$ elements.
- Off-diagonal ($e_1 \neq e_2$, necessarily vertex-disjoint): $\binom{p}{2}\binom{p-2}{2}$ ordered pairs of disjoint edges in $A$ times $(2p - 5)!!$ matchings of the remaining $2p - 4$ elements.

Summing both terms and factoring $\frac{p(p-1)}{4}(2p-5)!!$:
$$\sum_{r \equiv p \pmod 2} \frac{(p-r)^2}{4} W(p, r) = \frac{p(p-1)}{4}(2p-5)!!\bigl[2(2p - 3) + (p - 2)(p - 3)\bigr] = \frac{p^2(p-1)^2}{4}(2p-5)!!.$$
Multiplying by $\frac{p^2}{(p-1)^2}$ cancels $(p-1)^2$ identically and gives $\frac{p^4(2p-5)!!}{4}$. $\square$

---

## 4. Verification Summary

- **Zero-Float Exact-$\mathbb{Q}$ Verifier (`src/verify_susy_wormhole_variance.py`):** Pure stdlib `int`/`Fraction`, AST-audited zero floats, zero `/`. Certifies: (1) Exact Pochhammer series & $p=3$ positive $+2/(9N^2)$ vs $p \ge 4$ negative $-\frac{p(p-1)}{2N}$ sign-flip; (2) Exact $\mathbb{Q}(\sqrt{p})$ closed forms for $\overline{Z_{\mathrm{index}}}(2m, p)$ matching Boruch–Stanford at $(3, 4), (3, 12), (3, 16)$ and all $m=1..12, p=2..6$; (3) Exact Wick-sum identity for all $p = 2..15$; (4) Finite superalgebraic Schwarz–Zaboronsky identity check in $\Lambda(\psi_1, \psi_2)$.
- **Zero-Dependency Lean 4.36.0 Kernel (`lean/SusyWormholeLocalization.lean`):** Compiles with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, formalizing the abstract superalgebra Schwarz–Zaboronsky localization theorem (including the exact $Q^2 b = 0$ orbit-bump exactness theorem!), the universal Wick polynomial cancellation $2(2p-3) + (p-2)(p-3) = p(p-1)$, the exact $p = 3$ vs $p \ge 4$ sign-flip arithmetic, and the exact $(p=3, N=4, 12, 16)$ closed-form rational coefficients!
