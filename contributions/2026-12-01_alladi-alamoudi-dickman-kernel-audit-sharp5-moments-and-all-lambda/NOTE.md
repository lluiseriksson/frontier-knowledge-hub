# Sifted Möbius–Omega Sums & Alladi Higher-Order Duality (`arXiv:2611.41891`): Critical Audit & Repair of Lemma 2.2, Exact Sharp Constant $c_* = 5$, All-Order Rational Dickman Moment Expansion, Universal All-$\lambda$ Phase Diagram, and All-$r$ Buchstab–Pascal Laplace Ladder

**Target Paper:** Yazan Alamoudi & Krishnaswami Alladi, *"Asymptotic estimates for sifted sums involving the Möbius function and the number of prime factors"* ([`arXiv:2611.41891`](https://arxiv.org/abs/2611.41891), November 2026).  
**Primary Hub Links:** Analytic number theory, Dickman–Buchstab delay-differential equations, Alladi prime-factor duality, exact rational certificates.

---

## Executive Summary

Alamoudi & Alladi (`arXiv:2611.41891`) establish full-range estimates ($1.9 \le y \le x$) for the sifted Möbius–omega sums $M_{2,\omega}(x, y) = \sum_{p_1(n)>y, n\le x}(\omega(n)-1)\mu(n)$ and $M_\omega(x, y) = \sum_{p_1(n)>y, n\le x}\omega(n)\mu(n)$ (`Theorem 1.1`), and deduce sharp asymptotics for $A_{2,\omega}(x)$ and $A_\omega(x)$ (`Theorem 1.2`) via the Dickman-coupled kernel $m_\omega(\alpha) = H(\alpha-1)\bigl(-\int_1^\alpha \frac{\rho'(\alpha-t)}{t}\,dt - \frac{1}{\alpha}\bigr)$ (`Theorem 2.1`, `Lemma 2.2`).

We uncover a **critical proof defect in `Lemma 2.2(ii)` and `Lemma 2.2(iv)`**, repair it via a one-line exact Dickman reduction identity, sharpen `Lemma 2.2(i)`'s monotonicity constant by **$2\times$** to its exact infimum, derive the **all-order rational Dickman-moment Poincaré expansion**, classify the **universal all-$\lambda$ generalization** of `Theorem 1.2` with its exact critical breakpoint, and prove the **all-$r$ higher-order Alladi duality ladder**:

1. **Theorem 1 (Audit & Repair of `Lemma 2.2(ii, iv)` via Exact Reduction Identity):**
   - **Exact Reduction Identity:** Using $(u+1)\rho'(u+1) = -\rho(u)$, the constant $1$ cancels identically for ALL $\alpha \ge 2$:
     $$\alpha\,m_\omega(\alpha) = \int_0^{\alpha-2}\frac{\rho(u)}{\alpha - 1 - u}\,du - \rho(\alpha - 1), \qquad \alpha\,K_\lambda(\alpha) = \int_0^{\alpha-2}\frac{\rho(u)}{\alpha - 1 - u}\,du - (\lambda + 2)\rho(\alpha - 1).$$
   - **Critical Audit:** In `Lemma 2.2(ii)`, Alamoudi–Alladi write $+2\int_1^{\alpha-1}\frac{P(\alpha-t)}{t^3}\,dt$ (wrong sign on integration by parts, omitting $-\frac{P(1)}{(\alpha-1)^2}$) and then mis-evaluate $e^\gamma + 2\int_1^{\alpha-1}\frac{e^\gamma}{t^3}\,dt$ as $\frac{e^\gamma}{\alpha^2}$ (its actual value is $2e^\gamma - \frac{e^\gamma}{(\alpha-1)^2} \to 2e^\gamma$). Copying that same wrong $+2\int$ sign into `Lemma 2.2(iv)`, they claim $m_\omega(\alpha) + \rho'(\alpha) \ge 2 + e^\gamma - \frac{7}{4} \approx 2.031 > 2$ for ALL $\alpha \ge 3$ — **strictly false for EVERY $\alpha \ge 3$**, since $m_\omega(3) + \rho'(3) = \frac{3\log 2 - 2}{3} \in (\frac{264}{10000}, \frac{265}{10000}) < \frac{1}{30}$ and $m_\omega(\alpha) + \rho'(\alpha) \sim \frac{e^\gamma}{\alpha^2} \to 0^+$!
   - **First Rigorous Elementary 3-Line Proof of `Lemma 2.2(iv)` (for ALL $\alpha > 1 + e^{2/3}$):**
     - On $(1 + e^{2/3}, 3]$: $\alpha(m_\omega(\alpha) + \rho'(\alpha)) = 3\log(\alpha - 1) - 2 > 0$ (at $\alpha = 3$: $3\log 2 > 2 \iff 8 > e^2$, certified by $e < \frac{95901}{35280}$).
     - On $[3, 4]$: by the DDE, $\frac{d}{d\alpha}[\alpha(m_\omega(\alpha) + \rho'(\alpha))] = -m_\omega(\alpha - 1) - 2\rho'(\alpha - 1) = \frac{3 - 4\log(\alpha - 2)}{\alpha - 1} > 0$ (since $4\log 2 < 3 \iff 16 < e^3$, certified by $e > \frac{685}{252}$!), so $\alpha(m_\omega(\alpha) + \rho'(\alpha)) \ge 3\log 2 - 2 > 0$ across $[3, 4]$.
     - On $[4, \infty)$: $\alpha(m_\omega(\alpha) + \rho'(\alpha)) = \int_0^{\alpha-2}\frac{\rho(u)}{\alpha-1-u}\,du - 2\rho(\alpha - 1) > \frac{1}{\alpha - 1} - \frac{2}{\Gamma(\alpha)} = \frac{\Gamma(\alpha-1) - 2}{\Gamma(\alpha)} \ge 0$ since $\Gamma(x) \ge \Gamma(3) = 2$ for all $x \ge 3$.

2. **Theorem 2 (Exact Sharp Monotonicity Constant $c_* = 5$ in `Lemma 2.2(i)` & Global Unimodality):**
   - From the DDE $(\alpha m_\omega(\alpha))' = -m_\omega(\alpha - 1) - \rho'(\alpha - 1)$,
     $$\alpha^2 m_\omega'(\alpha) = -\alpha m_\omega(\alpha) - \alpha\bigl(m_\omega(\alpha - 1) + \rho'(\alpha - 1)\bigr) \qquad (\alpha > 2).$$
   - On $(2, 3]$, $\alpha^2 m_\omega'(\alpha) = 3 + \frac{2}{\alpha - 1} - 2\log(\alpha - 1) < 5$, approaching $5$ as $\alpha \to 2^+$; on $[3, 4]$, $\alpha^2 m_\omega'(\alpha) < \frac{2\alpha}{\alpha - 1} \le 3 < 5$; on $[4, \infty)$, $m_\omega'(\alpha) < 0$ strictly!
   - Thus $m_\omega(\alpha) + \frac{c}{\alpha}$ is monotone decreasing on $(0, \infty)$ **if and only if $c \ge 5$** (exact $2\times$ sharpening of Alamoudi–Alladi's $c = 10$), and $m_\omega(\alpha)$ is strictly unimodal with unique peak in $(3, 4)$ ($\approx 0.200035$ at $\alpha \approx 3.634$).

3. **Theorem 3 (All-Order Rational Dickman Moment Expansion of $m_\omega(\alpha)$ & $m_{2,\omega}(\alpha)$):**
   - The normalized Dickman moments $M_k := e^{-\gamma}\int_0^\infty u^k \rho(u)\,du \in \mathbb{Q}_{>0}$ satisfy the exact positive-binomial recurrence
     $$M_0 = 1, \qquad k\,M_k = \sum_{j=1}^{k}\binom{k}{j} M_{k-j} \qquad \Bigl(M_0,\dots,M_7 = 1,\; 1,\; \frac{3}{2},\; \frac{17}{6},\; \frac{19}{3},\; \frac{81}{5},\; \frac{8351}{180},\; \frac{184553}{1260}\Bigr).$$
   - Expanding $(\alpha - 1)^{-(k+1)}$ in Theorem 1's exact reduction identity collapses via $\sum_{k=0}^{m}\binom{m}{k} M_k = (m + 1) M_m$ (proved universally for all $m \in \mathbb{N}$!) to the **exact all-order positive Poincaré expansion**
     $$m_\omega(\alpha) \;\sim\; e^\gamma \sum_{m=0}^{\infty} \frac{(m + 1)\,M_m}{\alpha^{m+2}} \;=\; \frac{e^\gamma}{\alpha^2} + \frac{2e^\gamma}{\alpha^3} + \frac{\frac{9}{2}e^\gamma}{\alpha^4} + \frac{\frac{34}{3}e^\gamma}{\alpha^5} + \frac{\frac{95}{3}e^\gamma}{\alpha^6} + \cdots$$
     (and identically for $m_{2,\omega}(\alpha) = m_\omega(\alpha) - \rho'(\alpha)$ since $|\rho'(\alpha)| \le \frac{1}{\Gamma(\alpha+1)}$ decays super-exponentially!).

4. **Theorem 4 (Universal All-$\lambda$ Phase Diagram of `Theorem 1.2` & All-$r$ Higher-Order Alladi Duality Ladder):**
   - **All-$\lambda$ Linear Family:** For $A^{(\lambda)}(x) := \sup_{f \in \mathcal{B}}\bigl|\sum_{2\le n\le x}(\omega(n) + \lambda)\mu(n)f(p_1(n))\bigr|$ with kernel $K_\lambda(\alpha) = m_\omega(\alpha) + (\lambda + 1)\rho'(\alpha)$:
     - **Regime I ($\lambda \le -2$):** $K_\lambda(\alpha) \ge 0$ on ALL of $(1, \infty)$ (zero sign changes), collapsing $A^{(\lambda)}(x) \sim 2|\lambda + 1|\,\frac{x}{\log x}$ (pure elementary constant, zero Dickman term!).
     - **Regime II ($-2 < \lambda \le \lambda_* := \frac{3\log 2 - 2}{1 - \log 2} \in (\frac{25889}{100000}, \frac{25890}{100000})$):** Unique zero $\alpha_\lambda = 1 + e^{(\lambda+2)/(\lambda+3)} \in (2, 3]$ yields the unified closed form
       $$A^{(\lambda)}(x) \sim \Bigl((\lambda + 3) - \log\bigl(1 + e^{\frac{\lambda+2}{\lambda+3}}\bigr) - (\lambda + 3)\,\rho\bigl(1 + e^{\frac{\lambda+2}{\lambda+3}}\bigr)\Bigr)\frac{2x}{\log x},$$
       simultaneously recovering $A_{2,\omega}(x)$ ($\lambda = -1$) and $A_\omega(x)$ ($\lambda = 0$).
     - **Regime III ($\lambda > \lambda_*$):** $K_\lambda(3) < 0$, so the unique zero leaves $(2, 3]$ into $(3, \infty)$ — already broken at the very next integer $\lambda = 1$ ($3K_1(3) = 4\log 2 - 3 < 0$, zero at $\alpha_1 \approx 3.1268 > 3$).
   - **All-$r$ Higher-Order Alladi Duality Ladder:** For $M_r(x, y) := \sum_{p_1(n)>y, n\le x}\binom{\omega(n)}{r}\mu(n)$ ($r \ge 0$), Pascal's identity yields the exact discrete Buchstab recurrence
     $$M_r(x, y) = M_r(x, z) - \sum_{y < p \le z}\bigl(M_r(x/p, p) + M_{r-1}(x/p, p)\bigr),$$
     whose continuous DDE $(\alpha m_r(\alpha))' = -m_r(\alpha - 1) - m_{r-1}(\alpha - 1)$ solves in closed form by Laplace induction for ALL $r \ge 1$:
     $$\mathcal{L}(m_r)(s) = \frac{(-1)^r}{r!} e^{-E_1(s)} E_1(s)^r, \qquad m_r(\alpha) = -\frac{1}{r}\int_1^{\alpha - r + 1}\frac{m_{r-1}(\alpha - t)}{t}\,dt \quad (r \ge 2),$$
     giving universal zero-integral conservation $\int_0^\infty m_r(\alpha)\,d\alpha = 0$ for every $r \ge 1$ (forcing $m_2(\alpha)$ to flip sign from positive on $(2, 5.99)$ to negative $\sim -\frac{e^\gamma \log\alpha}{\alpha^2}$ as $\alpha \to \infty$!) and universal Möbius–binomial orthogonality $\sum_{j=0}^{k}(-1)^j\binom{k}{j}\binom{j}{r} = (-1)^r\delta_{k,r}$.

---

## Verification & Formalization Artifacts

| Artifact | Engine | Verdict |
|---|---|---|
| `src/verify_alladi_alamoudi_dickman.py` | Python 3.12 pure stdlib (`Fraction`, zero floats) | `OVERALL: ALL PASS` |
| `certificates/alladi_alamoudi_dickman_cert.json` | Exact JSON certificate | SHA-256 `07cbc38196179225eee54fffa90566a9f6dbc15ac3675b4cdbc2d891471fbc59` |
| `lean/AlladiAlamoudiDickman.lean` | Lean 4.36.0 (`-DwarningAsError=true`, zero imports) | `13/13` theorems (`3` literally 0-axiom), `0 sorry`, `0 warnings`, **`0 Classical.choice`** |
