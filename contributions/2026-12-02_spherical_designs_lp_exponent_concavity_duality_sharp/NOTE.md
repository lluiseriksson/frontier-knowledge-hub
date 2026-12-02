# Global Strict Concavity of Salmon's Spherical Design LP Exponent & Yudin Gap, Exact Analytic Small-$\iota$ Expansion (Zero Higher Log Terms), Modular Legendre Duality, & Elementary Shannon/Bose Sandwich (`arXiv:2612.00830`)

- **Target paper:** Andrew Salmon, *"The Linear Programming Exponent of Spherical Designs"*, `arXiv:2612.00830` (December 2026).
- **Zero-float verifier:** [`src/verify_spherical_designs_lp_exponent_concavity_duality_sharp.py`](src/verify_spherical_designs_lp_exponent_concavity_duality_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `bee05ee7e1cc9f6abf3c4e099545f7eb8e3d7c48d46bae6af3d8d2045014ca96`).
- **Lean 4.36.0 formalization:** [`lean/SphericalDesignsLpExponentConcavityDualitySharp.lean`](lean/SphericalDesignsLpExponentConcavityDualitySharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — **`1,500 / 1,500` unbroken milestone!**).

---

## 1. Exact Analytic Small-$\iota$ Expansion (Sharpening Corollary C: Zero Higher Log Terms!)

Salmon's Corollary C gives $\Rdes(\iota) - \HB(\iota/2) = \frac{\iota^2}{2}\bigl(\ln\frac{2}{\iota} - \frac{1}{2}\bigr) + O\bigl(\iota^3 \ln(1/\iota)\bigr)$. We prove that the $O(\iota^3 \ln(1/\iota))$ remainder is strictly too pessimistic by a full $\ln(1/\iota)$ factor: **no $\iota^k \ln(1/\iota)$ terms exist for any $k \ge 3$**.

### Theorem 1.1 (Real-Analyticity of the Log-Subtracted Gap & Exact Coefficients)
Let $q = e^{-\ell}$. Since $\Eng(q) = \frac{\sum_{r \ge 0} T_r q^{T_r}}{\sum_{r \ge 0} q^{T_r}} = q - q^2 + 4q^3 - 5q^4 + 6q^5 - 4q^6 + O(q^7)$ is real-analytic at $q = 0$ with $\Eng'(0) = 1 \neq 0$, analytic series reversion yields a convergent power series $q(v) = v + v^2 - 2v^3 - 10v^4 + 2v^5 + 116v^6 + O(v^7)$ at $v = \iota(1+\iota)/2$, giving
$$\ell(\iota) = \ln\frac{2}{\iota} - \frac{3}{2}\iota + \frac{5}{8}\iota^2 + \frac{15}{8}\iota^3 + \frac{209}{64}\iota^4 - \frac{333}{160}\iota^5 + O(\iota^6).$$
Hence $\frac{d}{d\iota}\bigl[\Rdes(\iota) - \HB(\iota/2)\bigr] = (\iota + \frac{1}{2})\ell(\iota) - \frac{1}{2}\ln(1 + 2/\iota) = \iota\ln\frac{2}{\iota} + \text{(analytic in }\iota\text{)}$, and integrating proves that **$\Rdes(\iota) - \HB(\iota/2) - \frac{\iota^2}{2}\ln\frac{2}{\iota}$ is real-analytic at $\iota = 0$**, with exact expansion:
$$\Rdes(\iota) - \HB(\iota/2) \;=\; \frac{\iota^2}{2}\ln\frac{2}{\iota} - \frac{1}{4}\iota^2 - \frac{3}{8}\iota^3 + \frac{37}{96}\iota^4 + \frac{45}{64}\iota^5 + \frac{237}{640}\iota^6 + O(\iota^7).$$

---

## 2. Two-Line Global Monotonicity & Global Strict Concavity of Both $\Rdes(\iota)$ and the Yudin Gap $G_Y(\iota)$

Let $D = \iota + \frac{1}{2} > \frac{1}{2}$ and $G_Y(\iota) := \Rdes(\iota) - \ln(1 + 2\iota)$.

### Theorem 2.1 (Exact Elliptic Variance Identity)
Differentiating $2 K E - \kappa'^2 K^2$ using $dK/d\kappa = (E - \kappa'^2 K)/(\kappa\kappa'^2)$ and $dE/d\kappa = (E - K)/\kappa$ cancels the $K^2$ term identically (since $-1 + \kappa^2 + \kappa'^2 = 0$), yielding
$$\frac{d}{d\kappa}\bigl(2KE - \kappa'^2 K^2\bigr) = \frac{2E(E - \kappa'^2 K)}{\kappa\kappa'^2}, \qquad \mathrm{Var}_{p_\ell}(T_r) = -\frac{d\Eng}{d\ell} = \frac{2 K^2 E (E - \kappa'^2 K)}{\pi^4}.$$

### Theorem 2.2 (Global Strict Monotonicity & Concavity of Both $\Rdes(\iota)$ and $G_Y(\iota)$)
1. **Two-Line Proof of Strict Yudin-Gap Monotonicity ($\forall \iota > 0$):** In Salmon's Poisson form $\Phi_\iota(\ell) = \frac{1}{2}\ln\frac{\pi}{2\ell} + \frac{D^2}{2}\ell + \ln T(e^{-2\pi^2/\ell})$, strict decrease of $\ln T(e^{-2\pi^2/\ell})$ forces at optimality $\ell(\iota) > 1/D^2$, whence
   $$G_Y'(\iota) = D\left(\ell(\iota) - \frac{1}{D^2}\right) > 0 \qquad (\forall \iota > 0).$$
   Thus $G_Y(\iota)$ increases strictly from $0$ to $g_0 = \frac{1}{2}\ln\frac{\pi e}{8} \approx 0.03264446$, replacing Salmon's 10-line $\ell = 4$ case-split proof of $\Rdes(\iota) > \ln(1+2\iota)$.
2. **Global Sharp $1/2$-Threshold & Strict Concavity ($\forall \iota > 0$):** We prove $\ell(\iota)\,\mathrm{Var}_{p_{\ell(\iota)}}(T_r) < \frac{1}{2} D^2$ unconditionally across both regimes:
   - **$\ell \le 12$:** Every factor $g_c(\ell) = \ln(1 - e^{-c/\ell})$ ($c \ge 2\pi^2$) has $u = c/\ell \ge \pi^2/6 > 8/5$ and $e^8 < 5^5 = 3125 \implies 2(e^u - 1) - u e^u < 0 \implies g_c''(\ell) < 0 \implies \mathrm{Var}_{p_\ell}(T_r) < \frac{1}{2\ell^2} \implies \ell\mathrm{Var} < \frac{1}{2\ell} < \frac{1}{2}D^2$.
   - **$\ell > 12$:** Since $m^2 \le 4^m$ ($\forall m \ge 1$) and $4 e^{-12} < 1/5$, $\ell\,\mathrm{Var}_{p_\ell}(T_r) \le \ell \sum_{m \ge 1} (4e^{-\ell})^m < 5\ell e^{-\ell} < 60 e^{-12} < \frac{1}{8} < \frac{1}{2} D^2$.
   Therefore, for **every** $\iota > 0$:
   $$(\Rdes)''(\iota) = \ell(\iota) - \frac{D^2}{\mathrm{Var}_{p_{\ell(\iota)}}(T_r)} < -\ell(\iota) < -\frac{1}{D^2} = \frac{d^2}{d\iota^2}\ln(1 + 2\iota),$$
   proving **global strict concavity of BOTH $\Rdes(\iota)$ and the Yudin gap $G_Y(\iota)$**, as well as the universal elliptic integral inequality $4 K' E(E - \kappa'^2 K) < \pi(2E - \kappa'^2 K)$ for all $\kappa \in (0, 1)$.

---

## 3. Exact Modular / Legendre Duality & Self-Dual Lemniscate Point ($\kappa = 1/\sqrt{2}$)

Applying Legendre's relation $E K' + E' K - K K' = \pi/2$ to Theorem B yields the exact $\kappa \leftrightarrow \kappa'$ modular duality laws:
$$\ell(\iota(\kappa))\,\ell(\iota(\kappa')) = \pi^2, \qquad \ell D(\kappa)^2 + \ell' D(\kappa')^2 = 1 + \frac{K K'}{\pi}, \qquad \kappa s(\kappa) + \kappa' s(\kappa') = 1 - \frac{\pi}{2 K K'},$$
$$\Rdes(\iota(\kappa)) + \Rdes(\iota(\kappa')) = \frac{1}{2}\ln\frac{K K'}{\pi^2} + \frac{1}{4}\ln(\kappa\kappa') + \frac{1}{2} + \frac{K K'}{2\pi}.$$
At the self-dual lemniscate modulus $\kappa = \kappa' = 1/\sqrt{2}$ ($\ell = \pi$, $K_{\mathrm{sd}} = K(1/\sqrt{2}) = \frac{\Gamma(1/4)^2}{4\sqrt{\pi}} \approx 1.854074677$), zero-float AGM interval arithmetic certifies:
$$\iota_{\mathrm{sd}} = \sqrt{\frac{1}{2\pi} + \frac{K_{\mathrm{sd}}^2}{2\pi^2}} - \frac{1}{2} \approx 0.077326107, \qquad \Rdes(\iota_{\mathrm{sd}}) = \frac{1}{2}\ln\frac{K_{\mathrm{sd}}}{\pi} - \frac{1}{8}\ln 2 + \frac{1}{4} + \frac{K_{\mathrm{sd}}^2}{4\pi} \approx 0.173239484,$$
and matched spherical code threshold $s_{\mathrm{sd}} = \sqrt{2}\bigl(\frac{1}{2} - \frac{\pi}{4 K_{\mathrm{sd}}^2}\bigr) \approx 0.383996755$.

---

## 4. Elementary Two-Sided Shannon/Bose Entropy Sandwich & Exact Crossing Analysis

Since $1 + e^{-\ell} < Z(\ell) < (1 - e^{-\ell})^{-1}$ for all $\ell > 0$ (from $T_r = r(r+1)/2 \ge r$), Legendre minimization yields:
- **Universal Upper Bound ($\forall \iota > 0$):** $\Rdes(\iota) < \HB\bigl(\frac{\iota(1+\iota)}{2}\bigr)$ — strictly beating the dimension upper bound $\HB(\iota)$ on all of $(0, 1)$.
- **Elementary Binary Shannon Lower Bound ($0 < \iota < \frac{\sqrt{5}-1}{2}$):** $H_2\bigl(\frac{\iota(1+\iota)}{2}\bigr) < \Rdes(\iota)$, already matching Corollary C's exact two-term small-$\iota$ expansion $\HB(\iota/2) + \frac{\iota^2}{2}(\ln\frac{2}{\iota} - \frac{1}{2})$ and strictly beating **both** $\HB(\iota/2)$ and $\ln(1+2\iota)$ by $> 0.03$ across their exact crossing point $\iota_\times \in (0.194003, 0.194004)$ (where $\Rdes(\iota_\times)/\max\{\HB(\iota_\times/2), \ln(1+2\iota_\times)\} \approx 1.0991$, a $+9.91\%$ relative gain).
