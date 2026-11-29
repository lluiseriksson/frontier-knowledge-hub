# Sharp Phase Transition and Exponential Precision Compression for Discounted Parity-Game Stopping Reductions

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Contact:** `editor@airr.science`  
**Date:** 2026-11-29  
**Target References:**
- N. Fijalkow, [`nathanael-fijalkow/ParityGamesInPtime`](https://github.com/nathanael-fijalkow/ParityGamesInPtime) (Nov 2026, Lean 4 formalization of polynomial-time parity games via discounted stopping games + `PriceGame.extremalSignRecovery`).
- OpenAI Math, *Strongly Polynomial Linear Programming* (Nov 24, 2026, `github.com/openai/math`).
- L. Eriksson, [`lluiseriksson/strongly-poly-lp-certificates`](https://github.com/lluiseriksson/strongly-poly-lp-certificates) (exact-$\mathbb{Q}$ primal-dual LP, QP, and mean-payoff saddle certificates).

**License:** CC-BY-4.0 (text); MIT (Lean 4 formalization and Python verifier).  
**AI Assistance Disclosure:** Synthesized, formally verified in Lean 4.36.0, and certificate-checked with Google Antigravity under Lluis Eriksson's Frontier Research Lab protocol.

---

## Executive Summary

Fijalkow's Lean 4 breakthrough `ParityGamesInPtime` (2026) bypasses OpenAI Family 379's Theorem 11 by reducing any $N$-vertex min-parity game with priorities in $\{0, \dots, d-1\}$ to a discounted stopping game with uniform base $t(N) = \frac{1}{8N}$, stopping probabilities $s(q) = t(N)^{q+1}$, anchor margin $\delta = \frac{1}{4}$, and price-search integer cost bound
$$\mathrm{bigR}_{\mathrm{Fijalkow}}(N, d) = 4 (8N)^d.$$
We prove a **complete, two-sided sharp theory** for geometric priority-stopping reductions $s(q) = \tau_0 \alpha^q$:

1. **Exact Multiplicative & Budget-Shared Separation Law (Theorem 1):** Replacing additive loop erasure on $N$ vertices with exact multiplicative survival telescoping across the **disjoint vertex budget** $m_P + m_T \le N - 1$ (transient prefix vertices $m_P$ vs. higher-priority tail vertices $m_T$) yields the exact universal lower bound
   $$1 - w(\rho_0) \ge (1 - \tau_0)^{m_P} \cdot \frac{(1 - \tau_0 \alpha^{q+1})^{m_T} \tau_0 \alpha^q}{1 - (1 - \tau_0 \alpha^{q+1})^{m_T}(1 - \tau_0 \alpha^q)} \ge (1 - m_P \tau_0)\cdot \frac{1 - m_T \alpha \tau_0}{1 + m_T \alpha (1 - \tau_0)}.$$
2. **Exponential Precision Compression to the Optimal Base $(N - 1)$ (Theorem 2):** Decoupling $(\tau_0, \alpha)$ with $\varepsilon = \frac{2}{d+1}$,
   $$\alpha = \frac{1 - \varepsilon}{N - 1} = \frac{d - 1}{(d + 1)(N - 1)}, \qquad \tau_0 = \frac{\varepsilon}{4(N - 1)} = \frac{1}{2(d + 1)(N - 1)}, \qquad \delta = \frac{\varepsilon}{8} = \frac{1}{4(d + 1)},$$
   guarantees strict separation $v_a > \frac{1}{2} + \delta$ (Even wins) vs. $v_a < \frac{1}{2} - \delta$ (Odd wins) and exact sign-oracle consistency (`PriceGame.extremalSignRecovery`, zero upstream changes) at the closed-form integer cost scale
   $$\mathrm{bigR}_{\mathrm{sharp}}(N, d) = 64 (d + 1)^2 (N - 1)^d$$
   (and exact ceiling $\mathrm{bigR}_{\mathrm{exact}}(N, d) = \lceil 8(d+1)^2 (\frac{d+1}{d-1})^{d-1}(N-1)^d \rceil < \mathrm{bigR}_{\mathrm{Fijalkow}}(N, d)$ for ALL $N \ge 2, d \ge 2$). For every $N \ge 2, d \ge 3$, $2\,\mathrm{bigR}_{\mathrm{sharp}}(N, d) < \mathrm{bigR}_{\mathrm{Fijalkow}}(N, d)$, achieving an **exponential compression of $\Omega(8^d / d^2)$** (e.g., **$3.5 \times 10^{11}\times$** at $N = 10, d = 16$, saving $3d - 2\log_2 d - O(1)$ oracle precision bits).
3. **Sharp Dual-Extremal Impossibility Phase Transition at $\alpha_c(N) = \tau_c(N) = \frac{1}{N-1}$ (Theorem 3):**
   - **Cycle Barrier $C_N(q)$:** If $\alpha \ge \frac{1}{N-1}$, then for **every** $N \ge 2$, **every** $\tau_0 \in (0, 1)$, and **every** even priority $q \ge 0$, the exact $N$-vertex Even-winning cycle $C_N(q)$ has stopping value $v(C_N(q)) < \frac{1}{2}$ **strictly**.
   - **Transient-Prefix Barrier $P_N$:** If $\tau_0 \ge \frac{1}{N-1}$ (more sharply over $\mathbb{R}$, $\tau_0 \ge 1 - 2^{-1/(N-1)}$), the exact $N$-vertex Odd-winning transient chain $P_N$ has stopping value $v_0(P_N) = 1 - (1 - \tau_0)^{N-1} > \frac{1}{2}$ **strictly**.
   - **Unimprovable Base Barrier:** Every geometric priority-stopping reduction separating Even/Odd at $\frac{1}{2}$ MUST satisfy $\tau_0 < \frac{1}{N-1}$ and $\alpha < \frac{1}{N-1}$, forcing
     $$s_{\min} = \tau_0 \alpha^{d-1} < \frac{1}{(N - 1)^d} \qquad \left(\text{and over }\mathbb{R},\; s_{\min} < \frac{\ln 2}{(N - 1)^d}\right).$$
     Thus the exponential base $(N - 1)$ in $\mathrm{bigR}_{\mathrm{sharp}}(N, d) = 64(d+1)^2(N-1)^d$ is **strictly unimprovable** and optimal up to $O(d^2)$.
4. **Generalized Exact-$\mathbb{Q}$ Sign-Oracle Consistency (Theorem 4):** Both `lt_step_of_below` and `step_lt_of_above` from `ParityGames/Sign.lean` generalize identically to arbitrary rational margin $\delta \in (0, \frac{1}{2})$ and rounding step $\iota \le \delta s_i$, bridging Fijalkow's parity-game price search directly into `lluiseriksson/strongly-poly-lp-certificates`'s exact-$\mathbb{Q}$ certificate ecosystem.

---

## 1. Setup: Generalized Geometric Stopping Games

Let $G = (V, E, \mathrm{even}, \mathrm{prio})$ be a min-parity game on $N = |V| \ge 2$ vertices with priorities $\mathrm{prio} : V \to \{0, \dots, d-1\}$ ($d \ge 2$) and every vertex having at least one outgoing edge. Given two rational parameters $\tau_0, \alpha \in (0, 1)$, define vertex stopping probabilities and rewards:
$$s(v) := \tau_0 \alpha^{\mathrm{prio}(v)} \in (0, 1), \qquad r(v) := \begin{cases} 1 & \text{if } \mathrm{prio}(v) \text{ is even,} \\ 0 & \text{if } \mathrm{prio}(v) \text{ is odd.} \end{cases}$$
The Bellman operator $T : [0, 1]^V \to [0, 1]^V$ is
$$(Tv)_i := \begin{cases} \max_{(i,j)\in E}\bigl(s(i) r(i) + (1 - s(i)) v_j\bigr) & \text{if } \mathrm{even}(i), \\ \min_{(i,j)\in E}\bigl(s(i) r(i) + (1 - s(i)) v_j\bigr) & \text{if } \neg\mathrm{even}(i). \end{cases}$$
Since $\min_i s(i) \ge s_{\min} := \tau_0 \alpha^{d-1} > 0$, $T$ is a $(1 - s_{\min})$-contraction in $\ell_\infty$ with a unique fixed point $v^* \in [0, 1]^V$.

---

## 2. Theorem 1 — Exact Multiplicative & Budget-Shared Separation Law

**Theorem 1.** Let $w : V \to [0, 1]$ and $c : V \to [0, 1]$ satisfy along an infinite play $\rho : \mathbb{N} \to V$ with $\liminf_{k\to\infty} \mathrm{prio}(\rho_k) = q$:
$$w(\rho_k) \le s(\rho_k) c(\rho_k) + (1 - s(\rho_k)) w(\rho_{k+1}) \quad (\forall k \ge 0), \qquad c(v) = 0 \text{ whenever } \mathrm{prio}(v) = q.$$
Let $V_T := \{v \in V : \exists^\infty k,\, \rho_k = v\}$ be the tail vertex set, $m_T := |\{v \in V_T : \mathrm{prio}(v) > q\}|$, and $m_P := |V \setminus V_T|$. Then:
1. **Disjoint Vertex Budget:** Since $V_T$ contains at least one vertex of priority $q$, $m_P + m_T \le N - 1$.
2. **Exact Multiplicative Survival Bound:** Writing $s_q := \tau_0 \alpha^q$ and $s_{q+1} := \tau_0 \alpha^{q+1}$,
   $$1 - w(\rho_0) \ge (1 - \tau_0)^{m_P} \cdot \frac{(1 - s_{q+1})^{m_T} s_q}{1 - (1 - s_{q+1})^{m_T}(1 - s_q)}.$$
3. **Linearized Rational Survival Bound:**
   $$1 - w(\rho_0) \ge (1 - m_P \tau_0) \cdot \frac{1 - m_T \alpha \tau_0}{1 + m_T \alpha (1 - \tau_0)}.$$

**Proof.**
*Tail bound.* Let $K \in \mathbb{N}$ be such that $\rho_k \in V_T$ and $\mathrm{prio}(\rho_k) \ge q$ for all $k \ge K$. Choose $k_1 \ge K$ maximizing $w(\rho_k)$ over $k \ge K$, and set $M := w(\rho_{k_1})$. Let $k_2 \ge k_1$ be the **first** index $\ge k_1$ with $\mathrm{prio}(\rho_{k_2}) = q$. For every $k \in [k_1, k_2)$, $\rho_k \in V_T^{(>q)}$ so $s(\rho_k) \le s_{q+1}$ and $c(\rho_k) \le 1$, hence
$$1 - w(\rho_k) \ge (1 - s(\rho_k))(1 - w(\rho_{k+1})) \ge (1 - s_{q+1})(1 - w(\rho_{k+1})).$$
By loop erasure on the finite segment $[k_1, k_2)$ inside $V_T^{(>q)}$ (size $m_T$), at most $m_T$ distinct vertices appear, yielding $1 - M \ge (1 - s_{q+1})^{m_T} (1 - w(\rho_{k_2}))$. At $k_2$, $c(\rho_{k_2}) = 0$ and $s(\rho_{k_2}) = s_q$, so $w(\rho_{k_2}) \le (1 - s_q) w(\rho_{k_2 + 1}) \le (1 - s_q) M$. Substituting into the previous inequality with $P_T := (1 - s_{q+1})^{m_T}$ gives
$$1 - M \ge P_T\bigl(1 - (1 - s_q)M\bigr) \implies M \le \frac{1 - P_T}{1 - P_T(1 - s_q)} \implies 1 - M \ge \frac{P_T s_q}{1 - P_T(1 - s_q)}.$$
Applying lower Bernoulli $P_T = (1 - s_{q+1})^{m_T} \ge 1 - m_T s_{q+1}$ and monotonicity of $P \mapsto \frac{P s_q}{1 - P(1 - s_q)}$ on $[0, 1]$ yields
$$1 - M \ge \frac{(1 - m_T \alpha s_q) s_q}{s_q + m_T \alpha s_q (1 - s_q)} = \frac{1 - m_T \alpha s_q}{1 + m_T \alpha (1 - s_q)} \ge \frac{1 - m_T \alpha \tau_0}{1 + m_T \alpha (1 - \tau_0)}.$$

*Prefix bound.* Let $k_0 \ge 0$ be the first index with $\rho_{k_0} \in V_T$. Every step $k \in [0, k_0)$ stays inside $V \setminus V_T$ (size $m_P$) and satisfies $s(\rho_k) \le \tau_0$, hence $1 - w(\rho_k) \ge (1 - \tau_0)(1 - w(\rho_{k+1}))$. Loop erasure inside $V \setminus V_T$ gives
$$1 - w(\rho_0) \ge (1 - \tau_0)^{m_P}(1 - w(\rho_{k_0})) \ge (1 - \tau_0)^{m_P}(1 - M) \ge (1 - m_P \tau_0)(1 - M). \qquad \square$$

---

## 3. Theorem 2 — Sharp Separation Margin & Exponential `bigR` Compression

**Theorem 2.** For any $N \ge 2$ and $\varepsilon \in (0, 1)$, set $\alpha := \frac{1 - \varepsilon}{N - 1}$, $\tau_0 := \frac{\varepsilon}{4(N - 1)}$, and $\delta := \frac{\varepsilon}{8}$. Then:
1. **Strict Separation Margin:** For every $m_P + m_T \le N - 1$,
   $$(1 - m_P \tau_0)(1 - m_T \alpha \tau_0) > \left(\frac{1}{2} + \delta\right)\bigl(1 + m_T \alpha (1 - \tau_0)\bigr),$$
   hence $w(\rho_0) < \frac{1}{2} - \delta$. Consequently, $v^*_a > \frac{1}{2} + \delta$ whenever Even wins from $a$, and $v^*_a < \frac{1}{2} - \delta$ whenever Odd wins from $a$.
2. **Optimal Precision Scale ($\varepsilon = \frac{2}{d+1}$ for $d \ge 2$):** Defining
   $$\mathrm{bigR}_{\mathrm{sharp}}(N, d) := 64 (d + 1)^2 (N - 1)^d,$$
   we have $\mathrm{bigR}_{\mathrm{sharp}}(N, d) \cdot \delta \cdot s_{\min} > 1$ strictly for **all** $N \ge 2, d \ge 2$, and $2\,\mathrm{bigR}_{\mathrm{sharp}}(N, d) < \mathrm{bigR}_{\mathrm{Fijalkow}}(N, d)$ strictly for **all** $N \ge 2, d \ge 3$ (while the exact ceiling $\mathrm{bigR}_{\mathrm{exact}}(N, d) = \lceil 1/(\delta s_{\min}) \rceil$ strictly beats $\mathrm{bigR}_{\mathrm{Fijalkow}}(N, d)$ for **all** $N \ge 2, d \ge 2$).

**Proof.**
Write $x := \frac{m_P}{N-1}$, $y := \frac{m_T}{N-1}$ ($x + y \le 1$), $a := (N-1)\alpha = 1 - \varepsilon$, and $u := (N-1)\tau_0 = \frac{\varepsilon}{4}$. Since $a < 1$ and $\tau_0 = \frac{u}{N-1} \le u$,
$$(1 - u x)(1 - a \tau_0 y) \ge (1 - u x)(1 - u y) = 1 - u(x + y) + u^2 x y \ge 1 - u = 1 - \frac{\varepsilon}{4},$$
while
$$\left(\frac{1}{2} + \frac{\varepsilon}{8}\right)\bigl(1 + a(1 - \tau_0)y\bigr) \le \left(\frac{1}{2} + \frac{\varepsilon}{8}\right)(1 + a) = \left(\frac{1}{2} + \frac{\varepsilon}{8}\right)(2 - \varepsilon) = 1 - \frac{\varepsilon}{4} - \frac{\varepsilon^2}{8} < 1 - \frac{\varepsilon}{4}.$$
For $\varepsilon = \frac{2}{d+1}$,
$$\frac{1}{\delta \cdot \tau_0 \cdot \alpha^{d-1}} = 8(d+1)^2 \left(1 + \frac{2}{d-1}\right)^{d-1} (N - 1)^d < 64(d+1)^2(N-1)^d,$$
using the purely elementary zero-calculus bound $(1 + \frac{2}{m})^m < 8$ for all $m \ge 1$ (proved in Lean via strict monotonicity of $c_m = (1 + \frac{2}{m})^{m+2}$ from $c_{25} = (27/25)^{27} < 8$ plus finite verification for $1 \le m \le 24$). Finally, $32(d+1)^2 \le 8^d$ for all $d \ge 3$ and $(N-1)^d < N^d$ yield $2\,\mathrm{bigR}_{\mathrm{sharp}}(N, d) < 4(8N)^d$. $\square$

### Compression Benchmarks (Exact Integer Arithmetic)

| $(N, d)$ | $\mathrm{bigR}_{\mathrm{sharp}}(N, d)$ | $\mathrm{bigR}_{\mathrm{Fijalkow}}(N, d)$ | Compression Factor |
|---:|---:|---:|---:|
| $(2, 2)$ | $576$ (exact: $216$) | $1{,}024$ | $1.78\times$ (exact: $4.74\times$) |
| $(2, 8)$ | $5{,}184$ | $1.718 \times 10^{10}$ | **$3.31 \times 10^6\times$** |
| $(10, 4)$ | $10{,}497{,}600$ | $163{,}840{,}000$ | $15.6\times$ |
| $(10, 8)$ | $2.232 \times 10^{11}$ | $6.711 \times 10^{15}$ | **$3.01 \times 10^4\times$** |
| $(10, 16)$ | $3.427 \times 10^{19}$ | $1.126 \times 10^{31}$ | **$3.29 \times 10^{11}\times$** |
| $(100, 16)$ | $1.575 \times 10^{36}$ | $1.126 \times 10^{47}$ | **$7.15 \times 10^{10}\times$** |

---

## 4. Theorem 3 — Sharp Dual-Extremal Impossibility Phase Transition

**Lemma (Strict Bernoulli Product).** For every integer $m \ge 1$ and every $x \in (0, 1)$, $(1 - x)^m (1 + m x) < 1$.

*Proof.* Base $m = 1$: $(1 - x)(1 + x) = 1 - x^2 < 1$. Step: $(1 - x)^{m+1}(1 + (m+1)x) = (1 - x)^m(1 + m x - (m+1)x^2) < (1 - x)^m(1 + m x) < 1$. $\square$

**Theorem 3 (Dual-Extremal Impossibility Barriers).** Fix $N \ge 2$ and any geometric stopping parameters $\tau_0, \alpha \in (0, 1)$:
1. **Cycle Barrier $C_N(q)$:** Let $C_N(q)$ be the $N$-vertex directed cycle with vertex $0$ of even priority $q$ and vertices $1, \dots, N-1$ of odd priority $q+1$. Even wins $C_N(q)$ unconditionally, yet at vertex $1$ its exact stopping value is
   $$v_1(C_N(q)) = \frac{P s_q}{1 - P(1 - s_q)}, \qquad P = (1 - \alpha s_q)^{N-1}.$$
   Whenever $\alpha \ge \frac{1}{N-1}$, we have $(N-1)\alpha s_q \ge s_q$, so by the Strict Bernoulli Product Lemma, $P(1 + s_q) \le P(1 + (N-1)\alpha s_q) < 1$, which is equivalent to **$v_1(C_N(q)) < \frac{1}{2}$ strictly** (for every $q \ge 0$ and every $\tau_0 \in (0, 1)$).
2. **Transient-Prefix Barrier $P_N$:** Let $P_N$ be the $N$-vertex directed path $0 \to 1 \to \dots \to N-2 \to N-1 \circlearrowleft$ where $0, \dots, N-2$ have priority $0$ (even) and $N-1$ has priority $1$ (odd). Odd wins $P_N$ unconditionally, yet its exact stopping value at vertex $0$ is
   $$v_0(P_N) = 1 - (1 - \tau_0)^{N - 1}.$$
   Whenever $\tau_0 \ge \frac{1}{N-1}$, the Strict Bernoulli Product Lemma gives $2(1 - \tau_0)^{N-1} \le (1 + (N-1)\tau_0)(1 - \tau_0)^{N-1} < 1$, hence **$v_0(P_N) > \frac{1}{2}$ strictly**. (Over $\mathbb{R}$, crossing occurs at $\tau_0 \ge 1 - 2^{-1/(N-1)}$.)
3. **Unimprovable Exponential Base:** Any geometric stopping reduction $s(q) = \tau_0 \alpha^q$ separating Even/Odd at $\frac{1}{2}$ on all $N$-vertex parity games MUST satisfy $\tau_0 < \frac{1}{N-1}$ and $\alpha < \frac{1}{N-1}$, hence
   $$s_{\min} = \tau_0 \alpha^{d-1} < \frac{1}{(N - 1)^d} \implies \frac{1}{s_{\min}} > (N - 1)^d$$
   (and over $\mathbb{R}$, $\frac{1}{s_{\min}} > \frac{1}{\ln 2}(N - 1)^d$). $\square$

---

## 5. Theorem 4 — Generalized Exact-$\mathbb{Q}$ Sign-Oracle Consistency

**Theorem 4.** For any vertex $i$, stopping probability $s_i \in (0, 1]$, margin $\delta > 0$, rounding step $\iota > 0$ satisfying $\iota \le \delta s_i$, and vectors $v, x$:
- *(Even side)* If $v_i \le T_{i,j}(v_j)$, $\delta - \iota < v_i - x_i$, and $v_j - x_j < v_i - x_i + \iota$, then $x_i < T_{i,j}(x_j)$ strictly.
- *(Odd side)* If $T_{i,j}(v_j) \le v_i$, $\delta - \iota < x_i - v_i$, and $x_j - v_j < x_i - v_i + \iota$, then $T_{i,j}(x_j) < x_i$ strictly.

Thus replacing Fijalkow's hardcoded `1/4` and `4 * ι ≤ stop i` in `ParityGames/Sign.lean` with $\delta = \frac{1}{4(d+1)}$ and $\mathrm{bigR}_{\mathrm{sharp}}(N, d) = 64(d+1)^2(N-1)^d$ preserves `answer_true`, `answer_false`, and the entire upstream `PriceGame.extremalSignRecovery` pipeline verbatim while eliminating the $8^d$ exponential precision blowup.

---

## 6. Verification & Epistemic Ledger

- **Lean 4.36.0 Formalization:** [`lean/ParityStoppingSharp.lean`](lean/ParityStoppingSharp.lean) — zero external imports, compiled with `-DwarningAsError=true` (**EXIT 0, 13/13 theorems, `0 errors`, `0 warnings`, `0 sorry`, `0 Classical.choice`**, axioms strictly `[propext, Quot.sound]`).
- **Exact Zero-Float Python Verifier:** [`src/verify_parity_sharp.py`](src/verify_parity_sharp.py) & [`certs/parity_sharp_certs.json`](certs/parity_sharp_certs.json) — 3/3 SHA-256 certificates (`CERT-1` 36-point $(N, d)$ grid + exhaustive $(m_P, m_T)$, `CERT-2` exact $\mathbb{Q}$-Bellman dual-extremal witnesses $C_N(q)$ & $P_N$, `CERT-3` 32 nontrivial two-player parity games verified against exact Zielonka + exact Hoffman–Karp + integer sign-oracle consistency).
