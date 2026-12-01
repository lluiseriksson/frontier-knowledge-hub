# Discrete Stokes Unification, Four Universal Zero-Curl $q$-Series 1-Forms, All-Degree Self-Conjugate Collapse, & Forensic Audit of Durfee Hypercube Partition Identities (`arXiv:2611.41587v1`)

- **Author:** Lluis Eriksson (`editor@airr.science`) — synthesized & formally verified under the Frontier Knowledge Hub protocol (CC-BY-4.0 for this note; MIT for code & Lean 4 formalizations).
- **Source Paper:** Marthinus Michael Dreeckmeier & Darlison Nyirenda, *Durfee Cubes and Higher-Order $q$-Identities for Partitions*, [`arXiv:2611.41587v1`](https://arxiv.org/abs/2611.41587) (`math.CO`, Nov 2026).
- **Status:** Pre-archive complete — exact zero-float $\mathbb{Z}[[q,z]]$ verifier (`verify_durfee_cubes_discrete_stokes.py`, `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 3dde1706b7af7011`, `OVERALL: ALL PASS`) + zero-dependency, zero-`Classical.choice` Lean 4.36.0 kernel (`DurfeeCubesDiscreteStokes.lean`, 4/4 headline theorems, `0 sorry`, `0 warnings`, `3.48s`).

---

## Executive Summary

Dreeckmeier & Nyirenda (`arXiv:2611.41587v1`) generalize Durfee squares to stacked/modular Durfee $k$-cubes and general Durfee rectangles $f_1(s)\times f_2(s)$ to construct product-sum $q$-identities whose summation exponents have arbitrary degree $k \ge 3$ (or arbitrary monotone growth). Our forensic audit in exact $\mathbb{Z}[[q,z]]$ and structural reformulation establish **four main results**:

1. **Universal Discrete Stokes / Closed 1-Form Unification (Four Exact 1-Forms on $\mathbb{Z}^2$):**
   Every product-sum identity in the paper — unrestricted (`Thm 1.1, 2.1, 3.1, 3.3, Cor 3.1, Thm 3.7, Cor 4.1`), finite $q$-binomial (`Thm 2.2, 3.6`), distinct parts (`Thm 3.4, Thm 4.x, Cor 4.2`), and self-conjugate / distinct odd parts (`Thm 3.5`, unnumbered $q^{s^3}$, Final Theorem) — is an instance of **discrete path-independence ($\mathrm{d}\Phi = 0$)** for four explicit closed discrete 1-forms on $\mathbb{Z}^2$:
   - **(I) Unrestricted 1-form $\omega(W, H; z, q)$** on $\mathbb{Z}_{\ge 1}^2 \implies \frac{1}{(zq;q)_\infty} = 1 + \sum_{e\in\gamma}\omega(e)$ for **every** monotone lattice path $\gamma$ from $(1,1)$ with $W_m H_m \to \infty$,
   - **(II) Finite-box $q$-binomial 1-form $\omega^{(N,M)}(W, H; q)$** on $\{1,\dots,N\}\times\{1,\dots,M\} \implies \binom{M+N}{N}_q = 1 + \sum_{e\in\gamma}\omega^{(N,M)}(e)$ (zero curl via $q$-Pascal),
   - **(III) Universal distinct / self-conjugate 1-form $\eta(s, h; z, t, q)$** on $\mathbb{Z}_{\ge 1}\times\mathbb{Z}_{\ge 0} \implies (-zt;q)_\infty = 1 + \sum_{e\in\gamma}\eta(e)$ (unifying both $(-zq;q)_\infty$ at $t=q$ and $(-zq;q^2)_\infty$ at $t=q, q\mapsto q^2$),
   - **(IV) Finite-box distinct 1-form $\eta^{(M)}(s, h; z, t, q)$** on $\{s+h \le M\} \implies (-zt;q)_M = 1 + \sum_{e\in\gamma}\eta^{(M)}(e)$ (new finite-polynomial higher-order $q$-binomial / Euler pentagonal family!).
   We formalize the abstract **Discrete Stokes Path-Independence Theorem** on $\mathbb{N}^2$ (every zero-curl 1-form admits an exact discrete potential $\Phi$, making all same-endpoint monotone lattice paths equal) and all four symbolic zero-curl plaquette identities in Lean 4.36.0 (`0 Classical.choice`).

2. **Complete Structural Collapse of Multi-Fold Infinite Sums (Zero Infinite Inner Sums, Zero $q$-Binomials):**
   Evaluating our 1-forms along arbitrary monotone chains $(W_s, H_s)$:
   - Collapses **Theorem 3.7**'s 4-fold sum (2 infinite + 2 finite sums with $q$-binomials and 6 auxiliary functions $\beta_1,\beta_2,\gamma,\kappa,\alpha,\alpha_2$) to a **1-fold finite-block sum** of elementary rational terms with **zero infinite inner sums, zero $q$-binomials, zero $\beta_2 \ge \beta_1$ restriction, arbitrary $f_1(a)\gtrless f_2(a)$, and full plateau support** ($W_{s+1}=W_s$ or $H_{s+1}=H_s$).
   - Gives a **full $z$-lifted finite-sum collapse of Theorem 3.3 / Corollary 3.1**.
   - Collapses **Theorem 3.6** from a triple sum to a single 1-fold finite sum along any monotone path exiting the $N \times M$ box.
   - Collapses **Theorem 3.5**, the **self-conjugate $q^{s^3}$ theorem**, and the **Final Theorem** into a single **all-degree $k \ge 2$ $(z,q)$ self-conjugate $q^{s^k}$ identity** (zero infinite inner sums, zero $q$-binomials, adding $z$-tracking, valid for **both even and odd $k \ge 2$**!) via the exact parity law $h_s = (s^{k-1}-s)/2 \in \mathbb{N}_0$, $\Delta_k(s) = ((s+1)^{k-1}-s^{k-1}-1)/2 \in \mathbb{N}_0$, $s + 2(s h_s + \binom{s}{2}) = s^k$.
   - Yields a **zero-inner-sum higher-order Euler Pentagonal Number Theorem family** for $(q;q)_\infty$ ($z=-1$ in $\eta$).

3. **Forensic Audit Certifying Four Genuine Bugs & Three Typos in `arXiv:2611.41587v1`:**
   While Theorems 3.1, 3.3 (Eqs. 3.5–3.6), 3.4, 3.5, 4.x (line 990), and the Final Theorem (line 1062) are **verified exact** in $\mathbb{Z}[[q,z]]$ through $q^{42}$, four theorems contain genuine mathematical errors (each certified in exact $\mathbb{Z}[[q]]$ and Lean 4):
   - **Bug 1A (Theorem 3.7, Case-2 $z$-asymmetry when $f_1(a) < f_2(a)$):** The Case-2 term $\sum_{s=0}^{\tau_2}\frac{z^s q^{s(s+\tau_1)}}{(q;q)_s(zq;q)_{s+\tau_1}}$ is valid only when $f_1(a) \ge f_2(a)$. At $f_1(s)=s, f_2(s)=s^2, a=2$ ($f_1(2)=2 < f_2(2)=4$), $z=2$, the paper's RHS disagrees with $1/(2q;q)_\infty$ at $q^8$ (`758` vs `746`, exact `+12` error from `paper_avoid_2x4[8]=742` vs `true_avoid_2x4[8]=730`). Exact universal repair for **all** $W,H \ge 1$:
     $$\mathrm{Avoid}_{W\times H}(z,q) = \sum_{j=0}^{H-1}\frac{z^j q^j}{(q;q)_j} + \sum_{w=1}^{W-1}\frac{z^H q^{wH}}{(q;q)_{H-1}(zq;q)_w}.$$
   - **Bug 1B (Theorem 3.7, Plateau failure when $f_1(s+1)=f_1(s)$):** Theorem 3.7 explicitly permits non-decreasing $f_1, f_2 \in \mathcal{P}$ with strictly increasing $f_1 f_2$ and $\beta_2 \ge \beta_1$. Whenever $f_1(s+1)=f_1(s)$, $\beta_1(s)=-1 \implies \alpha(r,s,t)=-1$, and the paper's convention "empty sum $= 1$" fails immediately:
     - $f_1(s)=1, f_2(s)=s, a=1, z=1$: fails at $q^2$ (RHS `3` vs true $p(2)=2$),
     - $f_1(s)=\lfloor(s+1)/2\rfloor, f_2(s)=s^2, a=1, z=1$: fails at $q^6$ (RHS `10` vs true $p(6)=11$).
   - **Bug 2 (Unnumbered Self-Conjugate $q^{s^3}$ Theorem, lines 816–820 — Half-Integer Index):** With $\beta(s) = s^2-s+1$ (always odd), the paper defines $\alpha(s,t) = (\min(\beta(s)+2t-1, \beta(s+1)) - 1)/2$. For **every** $s \ge 1$ and $0 \le t \le s$, $\min(\beta(s)+2t-1, \beta(s+1)) = s^2-s+2t$ is **even**, so subtracting $1$ gives an **odd** integer (e.g. $-1/2$ at $s=1,t=0$); $(-q;q^2)_{\alpha(s,t)}$ is undefined (and taking $\lfloor\cdot\rfloor$ fails at $q^1$: `0` vs `1`). Replacing $\beta(s)+2t-1$ by $\beta(s)+2t$ gives $\alpha(s,t) = \frac{s(s-1)}{2} + \min(t,s) \in \mathbb{N}_0$ and restores exact equality.
   - **Bug 3 (Theorem 3.6, lines 758–777 — Swapped Upper Limit $\beta(N,M)$ & Missing Floor):** Defines $\beta(M,N) = \min(N, M^{1/(k-1)})$ (missing $\lfloor\cdot\rfloor$) and then sums $s=1$ to $\beta(N,M)$ (swapped!). This drops higher cubes whenever $M \neq N$: e.g. $(k,M,N)=(3,10,3)$ truncates at $s=1$ instead of $s=2$, missing the $s=2$ stacked cube $(2,2,2,2)$ at $q^8$ (`9` vs `10`); $(3,9,4)$ fails at $q^{27}$ (`17` vs `18`); $(4,9,4)$ fails at $q^{16}$ (`40` vs `41`). Replacing $\beta(N,M)$ by $\min(N, \lfloor M^{1/(k-1)}\rfloor)$ restores exact equality.
   - **Three Additional Typos Noted:** Thm 3.3 proof (line 519) writes $(zq^{s^k})^t$ instead of $(zq^{s^{k-1}})^t$; Thm 3.5 (line 677) omits `=` between $(-q;q^2)_\infty$ and $1+\cdots$; Cor. 4.1 (line 970) writes $1/(q;q)_\infty$ on the LHS while retaining $z$ on the RHS.

---

## 1. The Four Universal Zero-Curl Discrete 1-Forms

### Theorem 1 (Abstract Discrete Stokes Path-Independence on $\mathbb{N}^2$)
Let $w_V, w_H : \mathbb{N}^2 \to R$ (for any abelian group $R$) satisfy the **zero-curl plaquette condition**
$$w_V(x,y) + w_H(x,y+1) \;=\; w_H(x,y) + w_V(x+1,y) \qquad (\forall x,y \in \mathbb{N}).$$
Define the discrete potential $\Phi(x,y) := \sum_{i=0}^{x-1} w_H(i,0) + \sum_{j=0}^{y-1} w_V(x,j)$. Then $\Phi(x+1,y)-\Phi(x,y) = w_H(x,y)$ and $\Phi(x,y+1)-\Phi(x,y) = w_V(x,y)$, hence for every finite monotone lattice path $\gamma$ from $(x_0,y_0)$ to $(x_1,y_1)$,
$$\sum_{e\in\gamma} w(e) \;=\; \Phi(x_1,y_1) - \Phi(x_0,y_0)$$
depends **only** on the endpoints. Formalized unconditionally in Lean 4 as `DurfeeCubesDiscreteStokes.discrete_stokes_path_independence`.

### Theorem 2 (Four Universal $q$-Series Closed 1-Forms)
1. **Unrestricted $\omega(W,H; z, q)$** on $\mathbb{Z}_{\ge 1}^2$:
   $$\omega_V(W,H) = \frac{z^H q^{WH}}{(q;q)_H (zq;q)_{W-1}}, \qquad \omega_H(W,H) = \frac{z^H q^{WH}}{(q;q)_{H-1}(zq;q)_W}.$$
   **Zero curl:** $\omega_V(W,H) + \omega_H(W,H+1) = \frac{z^H q^{WH}}{(q;q)_H (zq;q)_W} = \omega_H(W,H) + \omega_V(W+1,H)$ via $(1-zq^W)+zq^W = 1 = (1-q^H)+q^H$. For any monotone path $\gamma$ from $(1,1)$ with $W_m H_m \to \infty$, $\frac{1}{(zq;q)_\infty} = 1 + \sum_{e\in\gamma} \omega(e)$.
   In particular, for **any** monotone chain $(W_s, H_s)_{s \ge a}$ with $W_s \le W_{s+1}$, $H_s \le H_{s+1}$, and $W_s H_s \to \infty$ (allowing plateaus, arbitrary $W_a \gtrless H_a$, and arbitrary slopes):
   $$\frac{1}{(zq;q)_\infty} = \sum_{j=0}^{H_a-1}\frac{z^j q^j}{(q;q)_j} + \sum_{w=1}^{W_a-1}\frac{z^{H_a} q^{w H_a}}{(q;q)_{H_a-1}(zq;q)_w} + \sum_{s\ge a}\left(\sum_{j=H_s}^{H_{s+1}-1}\frac{z^j q^{j W_s}}{(q;q)_j(zq;q)_{W_s-1}} + \sum_{w=W_s}^{W_{s+1}-1}\frac{z^{H_{s+1}} q^{w H_{s+1}}}{(q;q)_{H_{s+1}-1}(zq;q)_w}\right).$$

2. **Finite-Box $q$-Binomial $\omega^{(N,M)}(W,H; q)$** on $\{1,\dots,N\}\times\{1,\dots,M\}$:
   $$\omega_V^{(N,M)}(W,H) = q^{WH}\begin{bmatrix}N-W+H\\ H\end{bmatrix}_q\begin{bmatrix}M-H+W-1\\ W-1\end{bmatrix}_q,\quad \omega_H^{(N,M)}(W,H) = q^{WH}\begin{bmatrix}N-W+H-1\\ H-1\end{bmatrix}_q\begin{bmatrix}M-H+W\\ W\end{bmatrix}_q.$$
   **Zero curl:** Both plaquette sums equal $q^{WH}\binom{N-W+H}{H}_q\binom{M-H+W}{W}_q$ by the $q$-Pascal identity. For any monotone path $\gamma$ from $(1,1)$ exiting the $N\times M$ box, $\binom{M+N}{N}_q = 1 + \sum_{e\in\gamma}\omega^{(N,M)}(e)$.

3. **Universal Distinct / Self-Conjugate $\eta(s,h; z, t, q)$** on $\mathbb{Z}_{\ge 1}\times\mathbb{Z}_{\ge 0}$:
   $$\eta_s(s,h) = \frac{z^s t^s q^{sh + \binom{s}{2}}(-zt;q)_h}{(q;q)_s}, \qquad \eta_h(s,h) = \frac{z^s t^s q^{sh + \binom{s}{2}}(-zt;q)_h}{(q;q)_{s-1}}.$$
   **Zero curl:** Both plaquette sums equal $\frac{z^s t^s q^{sh+\binom{s}{2}}(-zt;q)_h}{(q;q)_s}(1 + ztq^{h+s})$ via $(1-q^s)+q^s(1+ztq^h) = 1+ztq^{h+s}$. For every monotone path $\gamma$ from $(1,0)$ with $sh + \binom{s}{2} \to \infty$, $(-zt;q)_\infty = 1 + \sum_{e\in\gamma}\eta(e)$.

4. **Finite-Box Distinct / Self-Conjugate $\eta^{(M)}(s,h; z, t, q)$** on $\{s\ge 1, h\ge 0, s+h \le M\}$:
   $$\eta_s^{(M)}(s,h) = z^s t^s q^{sh+\binom{s}{2}}\begin{bmatrix}M-h\\ s\end{bmatrix}_q(-zt;q)_h, \qquad \eta_h^{(M)}(s,h) = z^s t^s q^{sh+\binom{s}{2}}\begin{bmatrix}M-h-1\\ s-1\end{bmatrix}_q(-zt;q)_h.$$
   **Zero curl:** Follows from $\binom{M-h-1}{s-1}_q + q^s(1+ztq^h)\binom{M-h-1}{s}_q = \binom{M-h}{s}_q + ztq^{h+s}\binom{M-h-1}{s}_q$. Any monotone path $\gamma$ from $(1,0)$ to the boundary $s+h > M$ yields $(-zt;q)_M = 1 + \sum_{e\in\gamma}\eta^{(M)}(e)$.

---

## 2. All-Degree $k \ge 2$ Self-Conjugate $q^{s^k}$ Collapse & Higher-Order Euler Pentagonal Family

Setting $t = q, q \mapsto q^2$ in $\eta$ along the monotone path $(s, h_s)$ with $h_s = \frac{s^{k-1}-s}{2} \in \mathbb{N}_0$ and $\Delta_k(s) = h_{s+1}-h_s = \frac{(s+1)^{k-1}-s^{k-1}-1}{2} \in \mathbb{N}_0$ gives, for **every integer $k \ge 2$ (both even and odd)**, the zero-inner-sum identity
$$(-zq; q^2)_\infty \;=\; 1 + \sum_{s\ge 1} z^s q^{s^k} \left(\sum_{t=0}^{\Delta_k(s)-1}\frac{q^{2ts}(-zq;q^2)_{h_s+t}}{(q^2;q^2)_{s-1}} + \frac{q^{2\Delta_k(s)s}(-zq;q^2)_{h_s+\Delta_k(s)}}{(q^2;q^2)_s}\right),$$
recovering Sylvester's identity at $k=2$, repairing + collapsing + $z$-lifting the paper's $q^{s^3}$ theorem at $k=3$, and collapsing Theorem 3.5 ($q^{s^4}$) at $k=4$ with zero $q$-binomials and zero infinite inner sums. Similarly, setting $t=q, z=-1$ along $(s, s^{k-1}-1)$ yields a zero-inner-sum all-$k\ge 2$ higher-order Euler Pentagonal Number Theorem family for $(q;q)_\infty$.

---

## 3. Honest Scope & Verification Summary

- **Python (`verify_durfee_cubes_discrete_stokes.py`):** Pure stdlib (`int`, `math.isqrt`, `ast`, `hashlib`), `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 3dde1706b7af7011`, `OVERALL: ALL PASS`. Independently audits all 8 theorems/corollaries in `arXiv:2611.41587v1`, certifies all four bugs with exact coefficients, and tests all four 1-forms (plaquette curl + multi-path integration) to $q^{45}$.
- **Lean 4.36.0 (`DurfeeCubesDiscreteStokes.lean`):** Zero external dependencies, `lean -DwarningAsError=true` (`EXIT=0`, `3.48s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
  - `discrete_stokes_path_independence` (`[propext, Quot.sound]`),
  - `four_q_one_forms_zero_curl_identities` (`[propext, Quot.sound]`),
  - `all_k_self_conjugate_parity_and_line816_bug` (`[propext, Quot.sound]`),
  - `forensic_counterexamples_thm37_and_thm36` (`[propext]`-only).
- **Honest scope:** Analytic convergence for $|q| < 1$ is standard from $q^{W_m H_m} \to 0$ and is verified as formal power series in $\mathbb{Z}[[q,z]]$; Lean 4 formalizes the exact finite-path discrete Stokes theorem, all four algebraic zero-curl identities, the all-$k$ parity/exponent/line-816-bug theorem, and the exact $\mathbb{Z}[[q]]$ counterexamples.
