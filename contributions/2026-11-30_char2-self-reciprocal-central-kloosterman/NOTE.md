# Characteristic-2 Central Coefficients of Self-Reciprocal Irreducible Polynomials: Exact Linear $L$-Function Hyper-Kloosterman Formula, Zero-Exception Classification ($n \ge 2$), Square-Root Equidistribution, and Exact Mod-$2^{k+1}$ / Mod-$2p$ Congruences

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-11-30
- **Frontier Target:** Hongfeng Wu & Li Zhu, *Central coefficients of self-reciprocal irreducible polynomials over finite fields of odd order*, `arXiv:2611.37758v1` (27 Nov 2026) — completing the omitted characteristic-$2$ theory ($q = 2^e$) in closed form
- **Contribution ID:** `#38` (`OPP-2026-11-30-46`, Sweep #31)
- **License:** CC-BY-4.0 (note), MIT (Python verifier & Lean 4.36.0 kernel)
- **Exact Python Verifier:** [`src/verify_char2_self_reciprocal.py`](src/verify_char2_self_reciprocal.py) — pure stdlib, zero floats (`float_consts=0, float_calls=0, div_ops=0`), `python -W error`, `SHA256-16: 4fa1703c94288828`, `OVERALL: ALL PASS`
- **Lean 4.36.0 Kernel:** [`lean/Char2SelfReciprocalKloosterman.lean`](lean/Char2SelfReciprocalKloosterman.lean) — zero imports, `-DwarningAsError=true`, **19/19 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`[propext]` / `[propext, Quot.sound]`)

---

## 1. Frontier Gap & Main Discovery

In `arXiv:2611.37758v1`, Wu & Zhu completely classified the existence and equidistribution of monic self-reciprocal irreducible polynomials of degree $2n$ with prescribed central coefficient $a \in \mathbb{F}_q$ over finite fields of **odd** order $q$:
- Existence exceptions persist up to degree $8$ ($n=4$ over $\mathbb{F}_3$, missing $a = 1$), requiring extensive finite-field casework, Artin–Schreier families, and Vaughan/Hayes bilinear bounds;
- For fixed odd $q$, the equidistribution error is $O_q(q^{3n/4})$ around main term $\frac{q^{n-1}}{2n}$, with explicit relative error $< 1/2$ proved for $n \ge 16$ ($q \ge 5$).

They explicitly set aside **characteristic two** ($q = 2^e$), noting only that $F(1) = a$ excludes $a = 0$ in every even degree.

We show that in characteristic $2$, the problem undergoes a **dramatic algebraic collapse** that solves **every** $(q = 2^e, n \ge 1, a \in \mathbb{F}_q)$ simultaneously in closed form, with **zero** finite-field lookup tables, **zero** Weil/elliptic-curve machinery needed for existence, **$q^{n/4}$ sharper** square-root equidistribution around the shifted main term $\frac{q^n}{2n(q-1)}$, explicit relative error $D_q^{(2)}(n) < 1/2$ for **all $n \ge 3, q \ge 2$** (vs. $n \ge 16$ for odd $q$), and an infinite 2-adic tower of exact hyper-Kloosterman congruences generalizing Carlitz (1969).

---

## 2. Theorem 1 — Exact Characteristic-2 Norm–Trace Bijection & Linear $L$-Function Hyper-Kloosterman Identity

Let $q = 2^e \ge 2$, $\operatorname{Tr} := \operatorname{Tr}_{\mathbb{F}_q/\mathbb{F}_2}$, $\psi_1(x) := (-1)^{\operatorname{Tr}(x)}$, and $N_q(n, a)$ denote the number of monic self-reciprocal irreducible polynomials $F(X) = X^{2n} + \sum_{i=1}^{n-1} b_i(X^{2n-i} + X^i) + aX^n + 1 \in \mathbb{F}_q[X]$ of degree $2n$ with central coefficient $a$.

> **Theorem 1.** For every $q = 2^e \ge 2$ and $n \ge 1$:
> 1. **Exact Bijection:** $N_q(n, 0) = 0$. For $a \in \mathbb{F}_q^\times$, $F(X) = X^n G(X + X^{-1})$ is monic self-reciprocal irreducible of degree $2n$ with central coefficient $a$ **if and only if** the monic reciprocal polynomial $H(Y) := a^{-1} Y^n G(Y^{-1}) \in \mathcal{M}_n(\mathbb{F}_q)$ is irreducible of degree $n$ with constant term $H(0) = a^{-1}$ and absolute trace $\operatorname{Tr}(\operatorname{tr}(H)) = 1$ (where $\operatorname{tr}(H) = [Y^{n-1}]H$, with $\operatorname{tr}(Y + c) = c$ at $n = 1$).
> 2. **Linear $L$-Function Collapse:** For every multiplicative character $\chi \in \widehat{\mathbb{F}_q^\times}$ (with $\chi(0) = 0$), the $L$-series $L(u, \chi, \psi_1) := \sum_{m=0}^\infty u^m \sum_{H \in \mathcal{M}_m} \chi(H(0))\psi_1(\operatorname{tr}(H))$ collapses identically to the linear polynomial
>    $$L(u, \chi, \psi_1) = 1 + G(\chi, \psi_1)\,u, \qquad G(\chi, \psi_1) := \sum_{c \in \mathbb{F}_q^\times} \chi(c)\psi_1(c),$$
>    where $G(1, \psi_1) = -1$ and $|G(\chi, \psi_1)| = \sqrt{q}$ for every $\chi \neq 1$.
> 3. **Exact Hyper-Kloosterman Identity:** Defining the weighted prime-power count
>    $$W_q(n, a) := \sum_{\substack{H \in \mathcal{M}_n \\ H(0)=a^{-1},\ \operatorname{Tr}(\operatorname{tr}(H))=1}} \Lambda(H) = \sum_{\substack{d \mid n \\ n/d \text{ odd}}} d \sum_{\substack{b \in \mathbb{F}_q^\times \\ b^{n/d} = a}} N_q(d, b),$$
>    we have for **every** $q = 2^e \ge 2$, **every** $n \ge 1$, and **every** $a \in \mathbb{F}_q^\times$:
>    $$W_q(n, a) = \frac{q^n + (-1)^n \sum_{\chi \neq 1} \chi(a) G(\chi, \psi_1)^n}{2(q - 1)} = \frac{q^n - 1}{2(q - 1)} + \frac{(-1)^n}{2}\,\mathrm{Kl}_n(\mathbb{F}_q; a^{-1}),$$
>    where $\mathrm{Kl}_n(\mathbb{F}_q; c) := \sum_{\substack{x_1, \dots, x_n \in \mathbb{F}_q^\times \\ x_1 \cdots x_n = c}} \psi_1(x_1 + \dots + x_n)$ is the $n$-dimensional hyper-Kloosterman sum over $\mathbb{F}_q$.

### Complete Proof
1. **Bijection:** In characteristic $2$, $F(1) = 1^n + \sum_{i=1}^{n-1} b_i(1 + 1) + a + 1 = a$, while $X + X^{-1}\big|_{X=1} = 0$, so $G(0) = F(1) = a$. If $a = 0$, then $Y \mid G(Y)$ so $(X + 1)^2 \mid F(X)$ and $N_q(n, 0) = 0$. For $a \neq 0$, write $G(Y) = Y^n + \dots + g_1 Y + a$. For a root $\beta \in \mathbb{F}_{q^n}$ of an irreducible $G$, $X^2 + \beta X + 1 = 0 \iff (X/\beta)^2 + (X/\beta) + \beta^{-2} = 0$, which is irreducible over $\mathbb{F}_{q^n}$ by Artin–Schreier iff $\operatorname{Tr}_{\mathbb{F}_{q^n}/\mathbb{F}_2}(\beta^{-2}) = 1$. By Frobenius invariance of trace, $\operatorname{Tr}_{\mathbb{F}_{q^n}/\mathbb{F}_2}(\beta^{-2}) = \operatorname{Tr}_{\mathbb{F}_{q^n}/\mathbb{F}_2}(\beta^{-1}) = \operatorname{Tr}(\operatorname{Tr}_{\mathbb{F}_{q^n}/\mathbb{F}_q}(\beta^{-1})) = \operatorname{Tr}(g_1 / a)$. Setting $H(Y) = a^{-1} Y^n G(Y^{-1})$ preserves irreducibility and maps $(G(0), g_1/a)$ bijectively to $(H(0)^{-1}, \operatorname{tr}(H))$.
2. **Even-power vanishing:** If $H = P^k$ ($k \ge 1$) is a prime power in characteristic $2$, then $\operatorname{tr}(P^k) = k\,\operatorname{tr}(P)$, which vanishes identically whenever $2 \mid k$ (giving $\operatorname{Tr}(0) = 0 \neq 1$), and equals $\operatorname{tr}(P)$ whenever $k$ is odd. Thus $W_q(n, a) = \sum_{d \mid n,\, n/d\text{ odd}} d \sum_{b^{n/d}=a} N_q(d, b)$.
3. **Linear $L$-function & orthogonality:** For $m \ge 2$, a monic $H(Y) = Y^m + t Y^{m-1} + \dots + c \in \mathcal{M}_m(\mathbb{F}_q)$ has independent coordinates $t \in \mathbb{F}_q$ and $c \in \mathbb{F}_q$, so $\sum_{H \in \mathcal{M}_m} \chi(H(0))\psi_1(\operatorname{tr}(H)) = q^{m-2}(\sum_{c \in \mathbb{F}_q^\times} \chi(c))(\sum_{t \in \mathbb{F}_q} \psi_1(t)) = 0$ for **every** $\chi$ (including $\chi = 1$, because $\sum_{t \in \mathbb{F}_q} \psi_1(t) = 0$!). At $m = 1$, $H(Y) = Y + c$ has $H(0) = \operatorname{tr}(H) = c$, giving coefficient $G(\chi, \psi_1)$. Hence $L(u, \chi, \psi_1) = 1 + G(\chi, \psi_1) u$. Taking $u \frac{d}{du} \log L(u, \chi, \psi_1)$ on the Euler product $\prod_P (1 - \chi(P(0))\psi_1(\operatorname{tr}(P)) u^{\deg P})^{-1}$ gives
   $$\sum_{H \in \mathcal{M}_n} \Lambda(H)\chi(H(0))\psi_1(\operatorname{tr}(H)) = (-1)^{n-1} G(\chi, \psi_1)^n \qquad (\forall n \ge 1,\ \forall \chi).$$
   For the untwisted sum ($\psi = 1$), $\sum_{H \in \mathcal{M}_n, H(0) \neq 0} \Lambda(H) = q^n - 1$ (only $H = Y^n$ has $H(0) = 0$ with $\Lambda(Y^n) = 1$), while for $\chi \neq 1$, $L(u, \chi, 1) = 1$, so $\sum_{H \in \mathcal{M}_n} \Lambda(H)\chi(H(0)) = 0$. Substituting into
   $$W_q(n, a) = \frac{1}{2(q - 1)} \sum_{\chi \in \widehat{\mathbb{F}_q^\times}} \chi(a) \sum_{H \in \mathcal{M}_n} \Lambda(H)\chi(H(0))\bigl(1 - \psi_1(\operatorname{tr}(H))\bigr)$$
   and using $G(1, \psi_1) = -1$ and $\sum_{\chi} \chi(a) G(\chi, \psi_1)^n = (q - 1)\mathrm{Kl}_n(\mathbb{F}_q; a^{-1})$ proves both equalities. Finally, $|G(\chi, \psi_1)|^2 = q$ for $\chi \neq 1$ follows directly from the exact multiplicative autocorrelation $A(u) = \sum_{x \in \mathbb{F}_q^\times} \psi_1(x)\psi_1(ux) = (q-1)\mathbf{1}_{u=1} - \mathbf{1}_{u \neq 1}$ (`cert_autocorr_F2_F4_F8_F16`). $\square$

### Immediate Exact Small-Degree Formulas
- **Binary ($q = 2$, $a = 1$):** Since $q - 2 = 0$, $W_2(n, 1) = 2^{n-1}$ identically, recovering Carlitz–Meyn: $N_2(n, 1) = \frac{1}{2n}\sum_{d \mid n,\, d\text{ odd}} \mu(d) 2^{n/d}$.
- **Quartics ($n = 2$, all $q = 2^e \ge 2$):** Since $2$ has no proper odd divisor, $W_q(2, a) = 2 N_q(2, a)$ yields the exact Kloosterman formula (characteristic-2 counterpart of Wu–Zhu's Proposition 2.1):
  $$N_q(2, a) = \frac{q + 1 + \mathrm{Kl}_2(\mathbb{F}_q; a^{-1})}{4}.$$
- **Sextics ($n = 3$, all $q = 2^e \ge 2$):**
  $$N_q(3, a) = \frac{q^2 + q + 1 - \mathrm{Kl}_3(\mathbb{F}_q; a^{-1}) - 2\sum_{b^3 = a}\mathbf{1}_{\operatorname{Tr}(b^{-1}) = 1}}{6}.$$

---

## 3. Theorem 2 — Complete Characteristic-2 Existence Classification (Zero Exceptions for $n \ge 2$)

> **Theorem 2.** Let $q = 2^e \ge 2$ and $n \ge 1$.
> 1. For every $n \ge 1$, $N_q(n, 0) = 0$.
> 2. For $n = 1$ and $a \in \mathbb{F}_q^\times$, $N_q(1, a) = 1$ if $\operatorname{Tr}(a^{-1}) = 1$, and $N_q(1, a) = 0$ otherwise (exact $q/2$ values realized).
> 3. **For EVERY $n \ge 2$, EVERY $q = 2^e \ge 2$, and EVERY $a \in \mathbb{F}_q^\times$: $N_q(n, a) \ge 1$ unconditionally.**

### Complete Proof (Zero Weil Bounds, Zero Finite-Field Tables!)
- **Case $n = 2$ (`quartic_positivity_all_q`):** By Theorem 1 and $|G(\chi, \psi_1)| = \sqrt{q}$ for all $q - 2$ nontrivial characters $\chi \neq 1$:
  $$2(q - 1)\cdot 2 N_q(2, a) \ge q^2 - (q - 2) q = 2q > 2(q - 1) \implies N_q(2, a) \ge 1.$$
  *(Adding Carlitz–Weil $|\mathrm{Kl}_2| \le 2\sqrt{q}$ further strengthens this to $N_q(2, a) \ge (\sqrt{q} - 1)^2 / 4$.)*
- **Case $n \ge 3$ (`positivity_n_ge_3_margin`, `positivity_n_ge_3_all_q`):** Summing Theorem 1 over all $a \in \mathbb{F}_q^\times$ cancels every $\chi \neq 1$, giving $\sum_{a \in \mathbb{F}_q^\times} W_q(d, a) = q^d / 2$ identically for every $d \ge 1$. Hence the total contribution of all proper odd prime powers ($d \mid n, n/d \ge 3$ odd, so $d \le \lfloor n/3 \rfloor$) is bounded by
  $$\sum_{\substack{d \mid n,\, d \le \lfloor n/3\rfloor \\ n/d \text{ odd}}} \frac{q^d}{2} \le \frac{1}{2}\sum_{j=1}^{\lfloor n/3\rfloor} q^j = \frac{q(q^{\lfloor n/3\rfloor} - 1)}{2(q - 1)}$$
  (`geom_sum_pow_identity`). Even replacing $q^{n/2}$ by the crude integer $q^{\lceil n/2\rceil}$ gives, since $\lceil n/2\rceil \le n - 1$ and $\lfloor n/3\rfloor \le n - 2$ for all $n \ge 3$:
  $$2(q - 1) n N_q(n, a) \ge q^n - (q - 2) q^{\lceil n/2\rceil} - q(q^{\lfloor n/3\rfloor} - 1) \ge q^n - (q - 2) q^{n-1} - (q^{n-1} - q) = q^{n-1} + q > 0.$$
  Thus $N_q(n, a) \ge 1$ unconditionally for every $q = 2^e \ge 2$, $n \ge 3$, and $a \in \mathbb{F}_q^\times$. At $(q, n) = (4, 3)$, the bound with $q^{3/2} = 8$ gives $18 N_4(3, a) \ge 64 - 16 - 12 = 36 \implies N_4(3, a) \ge 2$ (`sharp_q4_n3_min_2`), which is **exact** since $N_4(3, 1) = 2$ (`cert_exact_F4_n2_n3_counts`). $\square$

---

## 4. Theorem 3 — Uniform Square-Root Equidistribution & Explicit $D_q^{(2)}(n) < 1/2$ for All $n \ge 3$

> **Theorem 3.** For every $q = 2^e \ge 2$, every $n \ge 2$, and every $a \in \mathbb{F}_q^\times$:
> $$\left|N_q(n, a) - \frac{q^n}{2n(q - 1)}\right| \le \frac{q - 2}{2n(q - 1)} q^{n/2} + \frac{q(q^{\lfloor n/3\rfloor} - 1)}{2n(q - 1)}$$
> (and combining with Deligne's $|\mathrm{Kl}_n(\mathbb{F}_q; c)| \le n q^{(n-1)/2}$ replaces the first term by $\frac{1}{2n}\min\!\left(\frac{q-2}{q-1} q^{n/2},\, n q^{(n-1)/2} + \frac{1}{q-1}\right)$).
>
> Consequently, defining the characteristic-$2$ relative error $D_q^{(2)}(n) := \max_{a \in \mathbb{F}_q^\times}\left|\frac{2n(q-1) N_q(n,a)}{q^n} - 1\right|$, we have:
> 1. **Square-Root Exponent:** For fixed $q = 2^e$, $\left|N_q(n, a) - \frac{q^n}{2n(q-1)}\right| = O_q(q^{n/2}/n)$ — a full $q^{n/4}$ sharper than Wu–Zhu's odd-$q$ bound $O_q(q^{3n/4})$.
> 2. **Unconditional Explicit Half-Factor Bound for ALL $n \ge 3$:** For **every** $q = 2^e \ge 2$ and **every** $n \ge 3$ (vs. Wu–Zhu's $n \ge 16$ for odd $q$),
>    $$D_q^{(2)}(n) < \frac{1}{2}, \qquad \text{and hence} \qquad N_q(n, a) > \frac{q^n}{4n(q - 1)}.$$

### Proof of $D_q^{(2)}(n) < 1/2$ (Formalized in Lean 4.36.0)
- **$q = 2, n \ge 3$ (`equidist_half_q2_all_n_ge_3`):** $q - 2 = 0$, and $\lfloor n/3\rfloor \le n - 2$ gives $2\cdot 2(2^{\lfloor n/3\rfloor} - 1) \le 4\cdot 2^{n-2} - 4 < 2^n$.
- **$n = 3, q \ge 4$ (`taylor_shift_n3_identity`, `equidist_half_n3_all_q_ge_4`):** Squaring $2(q-2)q^{3/2} < q^3 - 2q(q-1)$ reduces after cancelling $q^2$ to $4q(q-2)^2 < (q^2 - 2q + 2)^2$. Substituting $q = t + 4$ ($t \ge 0$) gives the exact positive-coefficient polynomial identity
  $$(q^2 - 2q + 2)^2 - 4q(q - 2)^2 = t^4 + 8t^3 + 24t^2 + 40t + 36 \ge 36 > 0.$$
- **$n = 4, q \ge 2$ (`equidist_half_n4_all_q_ge_2`):** $2\bigl((q-2)q^2 + q(q-1)\bigr) = 2q^3 - 2q^2 - 2q < q^4$.
- **$n \ge 5, q \ge 4$ (`equidist_half_n_ge_5_all_q_ge_4`):** $\lceil n/2\rceil \le n - 2$ and $\lfloor n/3\rfloor \le n - 3$ give $2\bigl((q-2)q^{\lceil n/2\rceil} + q(q^{\lfloor n/3\rfloor} - 1)\bigr) \le 2(q-1)q^{n-2} - 2q < 2 q^{n-1} < q^n$. $\square$

---

## 5. Theorem 4 — Exact Infinite 2-Adic & Odd-Prime Hyper-Kloosterman Congruences

> **Theorem 4.** Let $q = 2^e \ge 2$ and $c \in \mathbb{F}_q^\times$.
> 1. **Power-of-Two Tower (`pow2_kloosterman_congruence`, `pow2_kloosterman_minus_one`):** For every $k \ge 1$,
>    $$\mathrm{Kl}_{2^k}(\mathbb{F}_{2^e}; c) \equiv -\frac{q^{2^k} - 1}{q - 1} \pmod{2^{k+1}}.$$
>    In particular, whenever $e \ge k + 1$, $\mathrm{Kl}_{2^k}(\mathbb{F}_{2^e}; c) \equiv -1 \pmod{2^{k+1}}$ (recovering Carlitz's 1969 $\mathrm{Kl}_2(\mathbb{F}_{2^e}; c) \equiv -1 \pmod 4$ at $k = 1, e \ge 2$, and extending it to an infinite 2-adic congruence tower for all $k \ge 1$).
> 2. **Odd-Prime Tower (`odd_prime_kloosterman_congruence`):** For every odd prime $p \ge 3$,
>    $$\mathrm{Kl}_p(\mathbb{F}_{2^e}; c) \equiv \frac{q^p - 1}{q - 1} - 2\cdot\#\bigl\{b \in \mathbb{F}_q^\times : b^p = c^{-1},\ \operatorname{Tr}(b^{-1}) = 1\bigr\} \pmod{2p}.$$

### Proof
1. Since $n = 2^k$ has no proper odd divisor, Theorem 1 gives $2^k N_q(2^k, c^{-1}) = W_q(2^k, c^{-1}) = \frac{q^{2^k}-1}{2(q-1)} + \frac{1}{2}\mathrm{Kl}_{2^k}(\mathbb{F}_q; c)$, so $\mathrm{Kl}_{2^k}(\mathbb{F}_q; c) + \frac{q^{2^k}-1}{q-1} = 2^{k+1} N_q(2^k, c^{-1}) \equiv 0 \pmod{2^{k+1}}$. When $e \ge k + 1$, $2^{k+1} \mid q$, so $\frac{q^{2^k}-1}{q-1} = 1 + q + \dots + q^{2^k - 1} \equiv 1 \pmod{2^{k+1}}$ (`geomSum0_mod_eq_one`).
2. For an odd prime $p$, the only odd divisors of $p$ are $1$ and $p$, so $p N_q(p, c^{-1}) + s_1 = \frac{q^p - 1}{2(q - 1)} - \frac{1}{2}\mathrm{Kl}_p(\mathbb{F}_q; c)$ where $s_1 = \sum_{b^p = c^{-1}} N_q(1, b)$, whence $\mathrm{Kl}_p(\mathbb{F}_q; c) - \left(\frac{q^p - 1}{q - 1} - 2 s_1\right) = -2p N_q(p, c^{-1}) \equiv 0 \pmod{2p}$. $\square$

---

## 6. Verification Audit Summary

- **Python (`verify_char2_self_reciprocal.py`, `python -W error`):**
  - Check 1: `12` full exhaustive bijection families over $\mathbb{F}_2$ ($n=1..5$), $\mathbb{F}_4$ ($n=1..4$), $\mathbb{F}_8$ ($n=1..3$).
  - Check 2: `72` exact hyper-Kloosterman identities against exhaustive irreducible counts + quartic/sextic/binary formulas over $\mathbb{F}_2, \mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_{16}$.
  - Check 3: `57` exact integer autocorrelation identities over $\mathbb{F}_2, \dots, \mathbb{F}_{32}$ certifying $|G(\chi, \psi_1)|^2 = q$.
  - Check 4: `228` power-of-two congruences ($k=1..4, n=2..16$) + `228` odd-prime congruences ($p=3,5,7,11$) across $\mathbb{F}_2..\mathbb{F}_{32}$.
  - Check 5: `176` $(q, n)$ pairs + exact $(4, 3)$ sharpness (`36 = 18 * 2`).
  - Check 6: AST zero-float audit (`float_consts=0, float_calls=0, div_ops=0`).
  - Digest: `SHA256-16: 4fa1703c94288828` (`OVERALL: ALL PASS`).
- **Lean 4.36.0 (`Char2SelfReciprocalKloosterman.lean`, `lean -DwarningAsError=true`):**
  - **19/19 theorems** compiled with exit code 0, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `0 Lean.ofReduceBool` (with all 4 finite-field executable certifications + `geomSum0_mod_eq_one` depending solely on `[propext]`).
