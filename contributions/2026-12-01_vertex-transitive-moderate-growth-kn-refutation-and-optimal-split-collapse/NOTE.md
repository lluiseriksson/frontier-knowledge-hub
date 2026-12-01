# Refutation of Unnormalized Return-Probability Bounds, Exact AM–GM Coulhon–Saloff-Coste Sharpening, and Optimal-Split Constant Collapse for Vertex-Transitive Random Walks (`arXiv:2611.41534`)

**License:** CC-BY-4.0 (note), MIT (code & Lean 4 formalization)
**Author:** Lluis Eriksson (`editor@airr.science`)
**Date:** 2026-12-01
**Target preprint:** David Guo, *Random Walks on Vertex-Transitive Graphs with Moderate Growth*, `arXiv:2611.41534` (math.PR / math.GR / math.CO).

---

## Executive Summary

In `arXiv:2611.41534`, David Guo extends the Diaconis–Saloff-Coste (1994) quadratic mixing-time framework from finite Cayley graphs to general finite connected vertex-transitive graphs of $(A, d)$-moderate growth, proving return-probability decay (`Theorem poly_growth_bound`), upper and lower mixing-time bounds (`Theorem main_thm`(i)–(ii)), and an $\ell^p$ mixing-time corollary.

We establish **four rigorous, exact results** on `arXiv:2611.41534` — combining a constructive infinite counterexample family, a 1-line degree-decay repair that rescues `Theorem main_thm`(i) for arbitrary unnormalized $a > 0$, a super-exponential $2^{\Omega(d^2)}$ constant collapse, and an exponential $4^d / (d+1)^2$ sharpening of the spectral-gap lower bound:

1. **Theorem 1 (Infinite Counterexample Family & Root-Cause Audit of `Theorem poly_growth_bound`):**
   As stated, `Theorem poly_growth_bound` asserts that if $\beta(j) \ge a j^d$ for all $1 \le j \le M$ ($a, d, M > 0$), then $P^{2m}(o,o) \le 2^{2 + \frac{3}{2}d + \frac{d^2}{2}} / (a (\eta m)^{d/2})$ for all $m \le 4M^2/\eta$. We prove this statement is **false for every complete graph $K_N$ with $N \ge 8{,}189$** equipped with the positive semi-definite symmetric transitive lazy walk $P(o,o) = 1/2$, $P(o,u) = \frac{1}{2(N-1)}$ ($u \neq o$), taking $M = 1$, $d = 1$, $a = N$, $\eta = \frac{1}{2(N-1)}$, and $m = 1 \le 8(N-1) = 4M^2/\eta$:
   $$P^2(o,o) = \frac{1}{4} + \frac{1}{4(N-1)} > \frac{16\sqrt{2(N-1)}}{N} = \frac{D}{m^{1/2}} \qquad (\forall N \ge 8{,}189),$$
   and in fact the bound fails across the growing range $1 \le m \le \lfloor \frac{1}{4}\log_2(N/512) \rfloor$ (and analogously for every $0 < d < 2$, where $a \eta^{d/2} \asymp N^{1 - d/2} \to \infty$). We isolate **three exact proof gaps** in lines 684–731 of `arXiv:2611.41534`:
   - **(Gap A — Unnormalized $r(n,m) < 1$):** When $a > 1$ and $r(n,m) < 1$, $\beta(\lfloor r(n,m) \rfloor) = \beta(0) = 1 < a r(n,m)^d$.
   - **(Gap B — Integer floor $\lfloor r(n,m) \rfloor$):** `Lemma bound_on_p2nm` sums over $|x| \le r(n,m)$, which counts $\beta(\lfloor r(n,m) \rfloor)$ vertices rather than $\beta(r(n,m))$ (losing up to a factor $2^d$ on $[1, 2)$ since $\lfloor r \rfloor \ge r/2$).
   - **(Gap C — Exponent monotonicity $S_1(\theta) \le d$):** Raising $X = (2/a)^{1/d}(2/\eta)^{1/2}$ from $S_1(\theta) = d(1 - \theta^{k-1})$ to $d$ requires $X \ge 1$ ($a \eta^{d/2} \le 2^{1+d/2}$), which fails whenever $a \eta^{d/2}$ is large (as on $K_N$ for $d < 2$).
   Because `Theorem main_thm`(i) invokes `Theorem poly_growth_bound` with $a = N/(A\gamma^d)$ (which can be arbitrarily large, e.g., $a = N$ on $K_N$ or $a \approx 2K$ on clique blow-ups $C_L[K_K]$), the proof of `Theorem main_thm`(i) as written also passes through the invalid $a > 1$ regime.

2. **Theorem 2 (Exact Algebraic AM–GM Sharpening of `Lemma bound_by_1_over_sqrt_2m`):**
   Applying AM–GM to $\{2m(1-\lambda),\; \lambda, \dots, \lambda\}$ ($2m$ copies) gives the exact extremal identity for every integer $m \ge 1$ and every PSD stochastic matrix $P$:
   $$\|(I - P)^{1/2} P^m\|_{2 \to 2}^2 \le \max_{\lambda \in [0,1]} (1-\lambda)\lambda^{2m} = \frac{(2m)^{2m}}{(2m+1)^{2m+1}} < \frac{1}{5m} < \frac{1}{4m},$$
   where the strict rational bound $(2m+1)^{2m+1} > 5m (2m)^{2m}$ follows for **all** $m \ge 1$ from just three binomial terms ($k = 0, 1, 2$: $(2m+1)(10m^2 - m) = 20m^3 + 8m^2 - m > 20m^3$), sharpening `Lemma bound_by_1_over_sqrt_2m` from $\frac{1}{2\sqrt{m}}$ to $\frac{1}{\sqrt{5m}}$ (asymptotically $\frac{1}{\sqrt{2 e m}}$) and boosting `Lemma bound_on_p2nm`'s radius constant from $\sqrt{\eta m / 2}$ to $\sqrt{5 \eta m / 8}$.

3. **Theorem 3 (1-Step Degree-Decay Pre-Bound & Unconditional Optimal-Split Repair of `Theorem poly_growth_bound` and `Theorem main_thm`(i) with Super-Exponential Constant Collapse):**
   - **Universal 1-Step Degree-Decay Lemma (for any PSD symmetric transitive walk on a $\Delta$-regular graph, $\Delta \ge 1$):** For $f = P^n_o$, $\sum_{u \sim v} f(u) f(v) \le \sum_u f(u) = 1$, hence
     $$A(2n) - A(2n+1) = \mathscr{E}_P(f,f) \ge \frac{\eta}{2} \sum_{u \in V} \sum_{v \sim u} (f(u) - f(v))^2 \ge \eta(\Delta A(2n) - 1),$$
     yielding the linear recurrence $A(2n+2) \le A(2n+1) \le (1 - \eta \Delta) A(2n) + \eta$ and closed-form pre-bound
     $$P^{2n}(o,o) \le \frac{1}{\Delta} + (1 - \eta \Delta)^n \le \frac{1}{\Delta} + e^{-\eta \Delta n} \qquad (\forall n \ge 0).$$
     Consequently, for **every** $\Delta \ge 1$, **every** $a > 0$ with $a \le \beta(1) = \Delta + 1$, and **every** integer $t \ge \lceil 2/\eta \rceil$, we obtain $P^t(o,o) \le \frac{3}{a}$ unconditionally.
   - **Unconditional Repaired Return-Probability Bound (ALL $a > 0$, ALL integers $d \ge 1, M \ge 1$):** Replacing the paper's dyadic halving $2^k = 2^{k-1} + 2^{k-1}$ (which forces the quadratic exponent $2^{d^2/2}$) by the optimal geometric split $2n = 2\lfloor \frac{d t}{2(d+1)} \rfloor$, $m = t - 2n$ above the base threshold $K_d = 8(d+1)/\eta$, and handling all three radius regimes ($r < 1$, $1 \le r \le M$ with exact floor $\lfloor r \rfloor \ge r/2$, and $r > M$ via $\beta(\lfloor r \rfloor) \ge \beta(M) \ge a M^d$) simultaneously, we prove that for every integer $t$ with $\frac{2}{\eta} \le t \le \frac{32(d+1) M^2}{\eta}$:
     $$P^t(o,o) \le \frac{2 \cdot (32(d+1))^{d/2}}{a (\eta t)^{d/2}} \quad (\text{PSD } P), \qquad P^{2m}(o,o) \le \frac{4 \cdot (32(d+1))^{d/2}}{a (\eta m)^{d/2}} \quad \left(\text{general } P,\; \frac{2}{\eta} \le m \le \frac{32(d+1)M^2}{\eta}\right).$$
     The discrete split factor satisfies $\left(\frac{4d+4}{4d-1}\right)^d < 5$ for **every** $d \ge 1$ (proved purely algebraically via 5-way integer Bernoulli splitting in Lean 4!), so the $5$'s from Theorem 2 and the split bound cancel identically!
   - **Repaired & Super-Exponentially Collapsed `Theorem main_thm`(i):** Substituting $M = \gamma$, $a = N/(A\gamma^d)$, and $m = \lceil 4\gamma^2/\eta \rceil \in [\frac{2}{\eta}, \frac{32(d+1)\gamma^2}{\eta}]$ gives a completely gap-free proof of `Theorem main_thm`(i) for ALL $(A, d)$-moderate growth graphs (including $a \gg 1$) with prefactor
     $$B_{\mathrm{opt}} = 2 \cdot (8(d+1))^{d/4} A^{1/2} \quad \text{vs.} \quad B_{\mathrm{paper}} = 2^{1 + \frac{d+d^2}{4}} A^{1/2}.$$
     This collapses the return-probability constant by **$2.05\times$ at $d = 5$**, **$11.94\times$ at $d = 6$**, **$6.82 \times 10^6\times$ at $d = 10$**, and **$9.18 \times 10^{40}\times$ at $d = 20$** (replacing $2^{d^2/2}$ by $O(d)^{d/2}$)!
   - *(Normalized regime $a \in (0, 2^d]$):* When $a \le 2^d$, the bound holds all the way down to $m = 1$ with no lower cutoff $m \ge 2/\eta$ needed.

4. **Theorem 4 (Exponential $4^d / (d+1)^2$ Collapse in `Theorem main_thm`(ii) Spectral-Gap & Mixing-Time Lower Bound):**
   In `arXiv:2611.41534` lines 975–990, restricting $\mathscr{E}_U(g,g) = \frac{1}{2N}\sum_{u,v} (g(u)-g(v))^2$ to $B_1 = \{|u| \le \gamma/4\}$ and $B_2 = \{|v| \ge 3\gamma/4\}$ omits the symmetric ordered pairs $(v, u) \in B_2 \times B_1$ (a direct $2\times$ loss) and fixes the radius fraction at $\alpha = 1/4$. Accounting for both disjoint ordered blocks $(B_1 \times B_2) \sqcup (B_2 \times B_1)$ and optimizing $\alpha \in (0, 1/2)$ to $\alpha_* = \frac{d}{2(d+1)}$ maximizes $(1 - 2\alpha)\alpha^d = \frac{1}{(d+1) 2^d (1+1/d)^d}$, sharpening `eq (pi1_bound)` from $D_{\mathrm{paper}} = 4^{2d+1} A^2 = 4 \cdot 16^d A^2$ to
   $$D_{\mathrm{opt}} = \frac{1}{2} (d+1)^2 \left(1 + \frac{1}{d}\right)^{2d} 4^d A^2 < \frac{e^2}{2} (d+1)^2 4^d A^2,$$
   improving the spectral-gap upper bound and $\ell^1$ mixing-time lower bound (`Theorem main_thm`(ii) and `Corollary eg_mixing_time`(ii)) by the exact factor
   $$\frac{D_{\mathrm{paper}}}{D_{\mathrm{opt}}} = \frac{8 \cdot 4^d}{(d+1)^2 (1 + 1/d)^{2d}} > \frac{8}{e^2} \cdot \frac{4^d}{(d+1)^2}$$
   for **every** $d \ge 1$: **`2.00×` at $d=1$**, **`2.81×` at $d=2$**, **`13.74×` at $d=4$**, **`105.17×` at $d=6$**, **`10,305×` at $d=10$**, and **`2.83 × 10^9×` at $d=20$**, while simultaneously relaxing the diameter threshold $\gamma \ge A 2^{2d+2}$ by an exponential $2^d / (d+1)$ factor.

---

## Honest Scope & Precision Notes

- **Integer floor in `Theorem main_thm`(ii):** Just as in line 980 of `arXiv:2611.41534` (which writes $\beta(\gamma/4) \ge (\gamma/4)^d N / (\gamma^d A)$), the closed-form $D_{\mathrm{opt}}$ applies directly when $\alpha_* \gamma \in \mathbb{Z}$ (or under the same continuous-radius bound); for arbitrary integer $\gamma \ge 2(d+1)$, using integer radius $r = \lfloor \alpha_* \gamma \rfloor \ge \alpha_* \gamma - 1$ multiplies $D_{\mathrm{opt}}$ by at most $(\frac{\alpha_* \gamma}{\alpha_* \gamma - 1})^{2d}$, which tends to $1$ as $\gamma \to \infty$ (and is already $< e^2$ for $\gamma \ge 2(d+1)^2/d$ and explicitly verified in exact rational arithmetic on cycles $C_L$ and tori $\mathbb{Z}_L^d$).
- **Small-$d$ crossover in Theorem 3:** Because Theorem 3 honors the exact integer floor $\lfloor r \rfloor \ge r/2$ (which `arXiv:2611.41534` omits at line 685), the rigorous repaired constant $4(32(d+1))^{d/2}$ beats the paper's $2^{2+(3d+d^2)/2}$ strictly for every $d \ge 5$ and by $2^{\Omega(d^2)}$ asymptotically (while being unconditionally true for all $a > 0$ at every $d \ge 1$). For $d = 1..4$, the paper's formula is smaller solely because it omits the floor factor $2^d$ and fails for $a > 1$.

---

## Verification Artifacts

- **Exact zero-float Python verifier:** [`src/verify_vertex_transitive_moderate_growth.py`](src/verify_vertex_transitive_moderate_growth.py) (pure stdlib `int`/`Fraction`/`ast`/`hashlib`, `AST 0/0/0`).
- **Lean 4.36.0 formalization (zero Mathlib, `0 Classical.choice`, `0 sorry`, `0 warnings`):** [`lean/VertexTransitiveModerateGrowth.lean`](lean/VertexTransitiveModerateGrowth.lean), proving universally for all `Nat`:
  1. `kn_counterexample_all_ge_8192`: universal $K_N$ refutation of `Theorem poly_growth_bound` for all $N \ge 8{,}192$ (plus exact minimal threshold $N = 8{,}189$).
  2. `coulhon_saloff_coste_amgm_gt_five`: universal rational AM–GM bound $(2m+1)^{2m+1} > 5m (2m)^{2m}$ for all $m \ge 1$.
  3. `optimal_split_discrete_bounds`: universal exact discrete split bounds $m \ge t/(d+1)$ and $(4d-1)(dt) \le 4d(d+1)(2n)$ for all $d \ge 1, t \ge 8(d+1) + 1$.
  4. `split_ratio_bound_all_d`: universal 5-way integer Bernoulli proof of $5(4d-1)^d > (4d+4)^d$ for **all** $d \ge 1$ (zero real analysis!).
  5. `base_case_dominance_all_d`: universal base-case closure $3 \cdot 8^{d/2} \le 2 \cdot 32^{d/2}$ (squared: $9 \cdot 8^d \le 4 \cdot 32^d$) for all $d \ge 1$.
  6. `alpha_opt_strictly_dominates_quarter`: universal dominance of $\alpha_* = \frac{d}{2(d+1)}$ over $\alpha = 1/4$ in `Theorem main_thm`(ii) (`8 * 4^d * d^(2d) > (d+1)^(2d+2)` for all $d \ge 1$, proved via $2$-way integer Bernoulli / elementary binomial bound!).
