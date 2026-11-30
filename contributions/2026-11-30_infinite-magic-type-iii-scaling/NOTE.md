# Optimal-Exponent Quantitative Magic–Modularity Law ($\frac{1}{2}\log V_N - \log 50$), Arbitrary-Qudit Hölder–Fejér Anti-Concentration, Exact Powers $\frac{1}{2}\log N$ Scaling, & Sharp Semifinite Constants

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Date (UTC):** `2026-11-30`
- **Target Paper:** Leo Shaposhnik, Lorenzo Leone, Lennart Bittel, Dimitris Saraidaris, Alexander Jahn, & Jens Eisert, *Infinite magic and the emergence of the continuum*, [`arXiv:2610.20790v1`](https://arxiv.org/abs/2610.20790v1) (Oct 14, 2026)
- **Bridged `lluiseriksson` Repositories:** `quantum-information-channels-geometry`, `stochastic-martingale-markov-geometry`, `harmonic-uncertainty-legendre-toeplitz`, `coding-discrete-information-geometry`
- **License:** CC-BY-4.0 (text), MIT (code & Lean 4 formalization)
- **AI Transparency Disclosure:** Synthesized, verified, and formatted with Google Antigravity under Lluis Eriksson's Frontier Research Lab protocol.

---

## 0. Context & Summary of Improvements over `arXiv:2610.20790v1`

Shaposhnik–Leone–Bittel–Saraidaris–Jahn–Eisert (`arXiv:2610.20790v1`, Theorem `thm:aw_magic`) prove that for a **qubit** ($d_j = 2$) Araki–Woods / Powers infinite tensor product factor (ITPFI) $M_A = \bigotimes_{j=1}^\infty (M_2(\mathbb{C}), \rho_j)$, the limiting factor $M_A$ is Type III if and only if the locally optimized min-relative entropy of magic diverges: $\sup_N \mathcal{D}_{\min,\mathrm{LO}}^{(N)}(\psi^N) = \infty$. However, their proof of the Type-III direction:
1. Applies only to **qubits ($d_j = 2$)**;
2. Uses the un-explicit **Kolmogorov–Rogozin anti-concentration inequality** (leaving the constant $C$ and convergence rate unspecified);
3. Gives **no quantitative divergence rate** (leaving open whether Type III requires linear $\Theta(N)$, polynomial, or logarithmic magic!), and no sharp explicit constant for the semifinite (Type I / II) upper bound.

We upgrade `2610.20790v1` into a **complete, two-sided, sharp quantitative law** valid for **arbitrary local qudit dimensions $d_j \ge 2$**, replacing Kolmogorov–Rogozin with a **6-line unified Hölder–Fejér proof** with completely explicit universal constants:

| Result | `arXiv:2610.20790v1` (Shaposhnik et al.) | **Our Contribution #12** |
|---|---|---|
| **Local Hilbert space dimensions** | Qubits ($d_j = 2$) only | **Arbitrary qudits $d_j \ge 2$** |
| **Anti-concentration engine** | Un-explicit Kolmogorov–Rogozin | **6-line unified Hölder–Fejér bound** ($Q_{X_N}(3) \le \frac{4.30}{\sqrt{V_N}}$) |
| **Type III magic lower bound** | Qualitative $\lim_N \mathcal{D}_{\min,\mathrm{LO}}^{(N)} = \infty$ | **Explicit optimal-exponent law:** $\mathcal{D}_{\min,\mathrm{LO}}^{(N)}(\psi^N) \ge \frac{1}{2}\log V_N(\psi^N) - \log 50$ |
| **Powers $\mathcal{R}_\lambda$ ($0<\lambda<1$) exact scaling** | Open | **Exact matching law:** $\mathcal{D}_{\min,\mathrm{LO}}^{(N)}(\psi_\lambda^{\otimes N}) = \frac{1}{2}\log N + \Theta_\lambda(1)$ (logarithmic magic suffices!) |
| **Semifinite Type I / II upper bound** | Qualitative $<\infty$ | **Exact sharp constants:** $\le (3\log\frac{3}{2})\sum_{c_j \le 1/3} h_j + \frac{1}{8}\sum_{c_j > 1/3} h_j$ |

---

## 1. Theorem 1 — Log-Free Top-Down Bucketing & Unified Qudit Hölder–Fejér Magic–Modularity Law

Let $\ket{\psi^N} = \bigotimes_{j=1}^N \ket{\psi_j}$ be any bipartite product state where $\rho_{A, j} = \operatorname{Tr}_{B_j}\ket{\psi_j}\bra{\psi_j}$ acts on $\mathbb{C}^{d_j}$ ($d_j \ge 2$) with positive Schmidt probabilities $\{p_{j, 1}, \dots, p_{j, d_j}\}$. Let $\lambda^{(N)}$ be the product probability distribution on $\Omega_N = \prod_{j=1}^N \{1, \dots, d_j\}$, $X_N(s) = -\log \lambda_s^{(N)} = \sum_{j=1}^N X_j(s_j)$ its random modular log-spectrum, and
$$\Phi(\lambda^{(N)}) := \sup_{\varnothing \neq S \subseteq \Omega_N} \frac{1}{|S|} \left(\sum_{s \in S} \sqrt{\lambda_s^{(N)}}\right)^2 \ge F_{\mathrm{STAB},\mathrm{LO}}^{(N)}(\psi^N).$$
Define the **qudit Araki–Woods modular variance**:
$$V_N(\psi^N) := \sum_{j=1}^N \sum_{1 \le r < u \le d_j} p_{j, r} p_{j, u} \min\left\{\left(\frac{1}{\pi}\log\frac{p_{j, r}}{p_{j, u}}\right)^2,\; 1\right\}.$$

### Lemma 1.1 (Log-Free Top-Down Flat-Overlap to Concentration Bound)
For **any** discrete probability distribution $\lambda$ on a finite set $\Omega$, $X(s) = -\log \lambda_s$, and **any** bucket width $h > 0$:
$$\Phi(\lambda) \le \frac{9}{1 - e^{-h/2}} \, Q_X(h), \qquad Q_X(h) := \sup_{a \in \mathbb{R}} \mathbb{P}\bigl(a \le X < a + h\bigr).$$

**Proof.** If $Q_X(h) > 1 - e^{-h/2}$ then $\Phi(\lambda) \le 1 < 9 Q_X(h)/(1 - e^{-h/2})$ trivially. Otherwise assume $Q := Q_X(h) \le 1 - e^{-h/2}$, fix any nonempty $S \subseteq \Omega$, and set $\mu := \log |S|$ and $A(S) := |S|^{-1/2} \sum_{s \in S} \sqrt{\lambda_s}$. Split $S$ into three disjoint regions using a continuous threshold $R \ge 0$:
1. **$S_- := \{s \in S : X(s) \le \mu\}$:** Partition $(-\infty, \mu]$ into $[\mu - (k+1)h, \mu - kh)$ ($k \ge 0$). On each bucket, $\sqrt{\lambda_s / e^\mu} = \lambda_s e^{(X(s)-\mu)/2} \le \lambda_s e^{-kh/2}$, so
   $$A(S_-) \le \sum_{k=0}^\infty Q \cdot e^{-kh/2} = \frac{Q}{1 - e^{-h/2}}.$$
2. **$S_{\mathrm{mid}} := \{s \in S : \mu < X(s) \le \mu + R\}$:** Partition $(\mu, \mu + R]$ **from the top down** into $(\mu + R - (j+1)h, \mu + R - jh]$ ($j \ge 0$). On bucket $j$, $X(s) - \mu \le R - jh$, so $\sqrt{\lambda_s / e^\mu} = \lambda_s e^{(X(s)-\mu)/2} \le \lambda_s e^{(R - jh)/2}$, yielding
   $$A(S_{\mathrm{mid}}) \le \sum_{j=0}^\infty Q \cdot e^{(R - jh)/2} = \frac{Q e^{R/2}}{1 - e^{-h/2}}.$$
3. **$S_{\mathrm{tail}} := \{s \in S : X(s) > \mu + R\}$:** Here $\lambda_s < e^{-\mu - R}$, so $\sqrt{\lambda_s / e^\mu} < e^{-\mu} e^{-R/2}$. Since $|S_{\mathrm{tail}}| \le |S| = e^\mu$,
   $$A(S_{\mathrm{tail}}) \le e^{-R/2}.$$

Choosing $e^{R/2} := \sqrt{(1 - e^{-h/2}) / Q} \ge 1$ balances $A(S_{\mathrm{mid}}) + A(S_{\mathrm{tail}}) = 2 \sqrt{Q / (1 - e^{-h/2})}$. Since $Q \le 1 - e^{-h/2}$, we also have $A(S_-) \le \sqrt{Q / (1 - e^{-h/2})}$, hence $A(S) \le 3 \sqrt{Q / (1 - e^{-h/2})}$. Squaring gives $\Phi(\lambda) \le 9 Q / (1 - e^{-h/2})$. $\square$

### Lemma 1.2 (6-Line Unified Qudit Hölder–Fejér Anti-Concentration Bound)
For any $h \in (0, 2\pi)$ and any independent qudit product state $\ket{\psi^N} = \bigotimes_{j=1}^N \ket{\psi_j}$ with $V_N(\psi^N) > 0$,
$$Q_{X_N}(h) \le \frac{2\sqrt{\pi}}{\operatorname{sinc}^2(h/4) \sqrt{V_N(\psi^N)}}, \qquad \operatorname{sinc}(u) := \frac{\sin u}{u}.$$

**Proof.** For $|x| \le h/2$, $\operatorname{sinc}^2(x/2) \ge \operatorname{sinc}^2(h/4) > 0$. By the exact Fejér Fourier identity $\operatorname{sinc}^2(x/2) = \int_{-1}^{1} (1 - |t|) e^{itx}\,dt$, taking expectations at $x = X_N - a$ gives
$$\mathbb{P}\bigl(|X_N - a| \le \tfrac{h}{2}\bigr) \le \frac{1}{\operatorname{sinc}^2(h/4)} \int_{-1}^{1} (1 - |t|) |\varphi_{X_N}(t)|\,dt \le \frac{1}{\operatorname{sinc}^2(h/4)} \int_{-1}^{1} |\varphi_{X_N}(t)|\,dt.$$
For each site $j$, the characteristic function of $X_j = -\log p_{j, r}$ satisfies the exact identity
$$|\varphi_{X_j}(t)|^2 = \left|\sum_{r=1}^{d_j} p_{j, r}^{1 - it}\right|^2 = 1 - 2\sum_{1 \le r < u \le d_j} p_{j, r} p_{j, u} \sin^2\left(\frac{t \Delta_{j, ru}}{2}\right), \qquad \Delta_{j, ru} := \left|\log\frac{p_{j, r}}{p_{j, u}}\right|.$$
Using $(1 - 2u)^{1/2} \le e^{-u}$, index all positive-gap pairs $\alpha = (j, r, u)$ with $a_\alpha = p_{j, r} p_{j, u}$ and $w_\alpha = a_\alpha \min\{(\Delta_\alpha/\pi)^2, 1\}$ ($\sum_\alpha w_\alpha = V_N$). Applying Hölder's inequality with exponents $p_\alpha = V_N / w_\alpha$ ($\sum_\alpha 1/p_\alpha = 1$):
$$\int_{-1}^{1} |\varphi_{X_N}(t)|\,dt \le \prod_\alpha \left(\int_{-1}^{1} \exp\bigl(-p_\alpha a_\alpha \sin^2(t \Delta_\alpha / 2)\bigr)\,dt\right)^{w_\alpha / V_N}.$$
Each single factor is at most $2\sqrt{\pi}/\sqrt{V_N}$:
- If $\Delta_\alpha \le \pi$: then $p_\alpha a_\alpha = V_N (\pi/\Delta_\alpha)^2$, and on $|t| \le 1$ we have $|t\Delta_\alpha/2| \le \pi/2$, so $\sin^2(t\Delta_\alpha/2) \ge (\Delta_\alpha/\pi)^2 t^2$, giving $p_\alpha a_\alpha \sin^2(t\Delta_\alpha/2) \ge V_N t^2$ and $\int_{-1}^1 e^{-V_N t^2}\,dt \le \sqrt{\pi}/\sqrt{V_N}$.
- If $\Delta_\alpha > \pi$: then $p_\alpha a_\alpha = V_N$. Setting $u = t\Delta_\alpha/2$ and $m = \lfloor \Delta_\alpha/\pi \rfloor \ge 1$,
  $$\int_{-1}^{1} e^{-V_N \sin^2(t\Delta_\alpha/2)}\,dt \le \frac{2}{\Delta_\alpha}\left\lceil\frac{\Delta_\alpha}{\pi}\right\rceil \int_{-\pi/2}^{\pi/2} e^{-V_N \sin^2 u}\,du \le \frac{2(m+1)}{m\pi} \int_{-\infty}^\infty e^{-4 V_N u^2/\pi^2}\,du \le \frac{4}{\pi} \cdot \frac{\pi^{3/2}}{2\sqrt{V_N}} = \frac{2\sqrt{\pi}}{\sqrt{V_N}}.$$
Taking the weighted geometric mean completes the proof. $\square$

### Theorem 1 (Universal Explicit Magic–Modularity Law for Arbitrary Qudits)
Evaluating Lemmas 1.1–1.2 at $h = 3$ certifies $\frac{9 \cdot 2\sqrt{\pi}}{(1 - e^{-3/2})\operatorname{sinc}^2(3/4)} < 49.72 < 50$ in pure rational arithmetic. Consequently, for **every** qudit product state $\ket{\psi^N} = \bigotimes_{j=1}^N \ket{\psi_j}$ ($d_j \ge 2$):
$$F_{\mathrm{STAB},\mathrm{LO}}^{(N)}(\psi^N) \le \Phi(\lambda^{(N)}) \le \frac{50}{\sqrt{V_N(\psi^N)}}, \qquad \mathcal{D}_{\min,\mathrm{LO}}^{(N)}(\psi^N) \ge \frac{1}{2}\log V_N(\psi^N) - \log 50.$$

---

## 2. Theorem 2 — Exact Matching $\frac{1}{2}\log N$ Law for Every Powers Type $\mathrm{III}_\lambda$ Factor $\mathcal{R}_\lambda$

### Theorem 2 (Exact Logarithmic Scaling & Sharpness of Exponent $\frac{1}{2}$)
Let $\mathcal{R}_\lambda$ ($0 < \lambda < 1$) be the Powers Type $\mathrm{III}_\lambda$ factor generated by $\ket{\psi_\lambda}^{\otimes N}$ with qubit Schmidt probabilities $(a, c) = \bigl(\frac{1}{1+\lambda}, \frac{\lambda}{1+\lambda}\bigr)$. For every integer $N \ge 1$ and $k = \lfloor c N \rfloor$:
$$F_{\mathrm{STAB},\mathrm{LO}}^{(N)}(\psi_\lambda^{\otimes N}) > \frac{1}{2} \binom{N}{k} a^{N-k} c^k,$$
and hence (by Robbins' Stirling inequality)
$$\frac{1}{2}\log N + \frac{1}{2}\log v_1(\lambda) - \log 50 \;\le\; \mathcal{D}_{\min,\mathrm{LO}}^{(N)}(\psi_\lambda^{\otimes N}) \;\le\; \frac{1}{2}\log N + \frac{1}{2}\log(2\pi a c) + \log 2 + O(N^{-1}).$$

**Proof.** Since $a > c$, the top $\sum_{j=0}^k \binom{N}{j} \ge \binom{N}{k}$ Schmidt eigenvalues $\lambda_i^\downarrow$ of $\ket{\psi_\lambda}^{\otimes N}$ all satisfy $\lambda_i^\downarrow \ge a^{N-k} c^k$. Choose the unique integer $m \in \{0, \dots, N\}$ with $\frac{1}{2}\binom{N}{k} < 2^m \le \binom{N}{k}$. Then the rank-$2^m$ flat stabilizer overlap gives
$$F_{\mathrm{STAB},\mathrm{LO}}^{(N)}(\psi_\lambda^{\otimes N}) \ge \frac{1}{2^m}\left(\sum_{i=1}^{2^m}\sqrt{\lambda_i^\downarrow}\right)^2 \ge \frac{1}{2^m}\left(2^m \sqrt{a^{N-k} c^k}\right)^2 = 2^m a^{N-k} c^k > \frac{1}{2}\binom{N}{k} a^{N-k} c^k. \quad \square$$

> **Physical Implication:** The $\frac{1}{2}$ exponent in Theorem 1 is **exact**. Generating a Type $\mathrm{III}_\lambda$ continuum factor from a lattice requires only **logarithmic** locally-optimized magic $\mathcal{D}_{\min,\mathrm{LO}}^{(N)} = \frac{1}{2}\log N + \Theta_\lambda(1)$, sharply contrasting with the linear $\Theta(N)$ scaling of un-optimized stabilizer magic.

---

## 3. Theorem 3 — Exact Sharp Semifinite Magic Upper Bound (Type I / II Factors)

For a qubit ITPFI sequence with $a_j \ge c_j \ge 0$ ($a_j + c_j = 1$) and Araki–Woods semifinite summands $h_j := c_j \min\bigl\{(\frac{a_j}{c_j} - 1)^2, 1\bigr\}$, choosing the computational basis state $\ket{00}$ when $c_j \le 1/3$ (fidelity $a_j$) and the Bell stabilizer state $\ket{\Phi^+}$ when $c_j > 1/3$ (fidelity $\frac{1}{2}(\sqrt{a_j} + \sqrt{c_j})^2 = \frac{1}{2} + \sqrt{a_j c_j}$) yields:

### Theorem 3 (Sharp Semifinite Constants $3\log\frac{3}{2}$ and $\frac{1}{8}$)
1. For every $c \in (0, 1/3]$, $-\log(1 - c) \le \bigl(3\log\frac{3}{2}\bigr)\, c$ (by convexity of $-\log(1-c)$ on $[0, 1/3]$, exact equality at $c = 1/3$).
2. For every $c \in [1/3, 1/2]$ (writing $x = 1 - 2c \in [0, 1/3]$, $h(c) = 2x^2/(1-x)$),
   $$-\log\left(\frac{1}{2} + \sqrt{c(1-c)}\right) \le \frac{1}{8}\, h(c) = \frac{x^2}{4(1 - x)},$$
   with exact asymptotic contact $\frac{1}{8}$ as $c \to \frac{1}{2}^-$. Proof: since $e^{-u} \le 1 - u + u^2/2$ for $u \ge 0$, it suffices that $1 - x^2 \ge \bigl(1 - \frac{x^2}{4(1-x)}\bigr)^4$, equivalently $Q(x) := 256(1 - x^2)(1 - x)^4 - (4 - 4x - x^2)^4 = x^3 R(x) \ge 0$ on $[0, 1/3]$, certified identically by the strictly positive Möbius transform $x = \frac{1}{3(1 + t)}$ ($t \ge 0$):
   $$3^5 (1 + t)^5 R\left(\frac{1}{3(1 + t)}\right) = 62208 t^5 + 241056 t^4 + 368064 t^3 + 276912 t^2 + 102768 t + 15071 > 0.$$
3. Consequently, every semifinite (Type I or Type II) qubit ITPFI factor satisfies
   $$\sup_{N \ge 1} \mathcal{D}_{\min,\mathrm{LO}}^{(N)}(\psi^N) \le \bigl(3\log\tfrac{3}{2}\bigr) \sum_{c_j \le 1/3} h_j + \frac{1}{8}\sum_{c_j > 1/3} h_j \le \bigl(3\log\tfrac{3}{2}\bigr) \sum_{j=1}^\infty h_j < \infty.$$

---

## 4. Verification & Reproducibility

- **Pure-Stdlib Exact-$\mathbb{Q}$ Verifier (ZERO Floats):** [`src/verify_magic_type_iii.py`](src/verify_magic_type_iii.py) emits [`certs/magic_type_iii_certs.json`](certs/magic_type_iii_certs.json) (SHA-256 `37c4027e4a147717...`), certifying $C_{\mathrm{univ}} < 49.72 < 50$, exact two-sided bounds on Powers Type $\mathrm{III}_\lambda$ states ($N = 4, 8, 16, 32, 64$) and a qutrit ($d = 3$) Type III state ($N = 2, 4, 6$), and the exact Möbius positivity certificate for the sharp constant $\frac{1}{8}$.
- **Lean 4.36.0 Formal Proof Draft (Staged — Compile Pending):** [`lean/InfiniteMagicTypeIII.lean`](lean/InfiniteMagicTypeIII.lean) encodes the Case-2 ceiling bound $2(m+1) \le 4m$, the exact rational certificate $C_{\mathrm{univ}} < 50$, the Theorem 2 power-of-2 shell-selection inequality, and the exact Theorem 3 degree-8 polynomial factorization $Q(x) = x^3 R(x)$ & Möbius positivity identity. *Honest status:* staged pending host Windows `lean.exe` stall recovery on `PC-man` (ready for `lean -DwarningAsError=true` on `MSI` or the next clear `PC-man` cycle).
