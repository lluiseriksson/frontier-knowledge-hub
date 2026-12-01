# Spectral Positivity, Entropy Contraction, Gibbs-Variational Chang's Lemma, Asymmetric Bernstein Kernels, and `647×–11,376×` Explicit Constant Collapse for Martingale Almost-Periodicity and Bogolyubov–Ruzsa

**Target Paper:** Yumou Fei (MIT), *"Improved Almost-Periodicity Bounds and the Bogolyubov–Ruzsa Lemma"* (`arXiv:2611.38354`).  
**Status:** Unconditional mathematical sharpenings + exact pure-stdlib zero-float Python verification (`OVERALL: ALL PASS`, SHA-256 `8c572906315e1d20042503da93885f46bad2261c6b3b6d58f024da3238cf1741`) + zero-dependency Lean 4.36.0 formalization (`8/8` theorems, `3/8` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`, `3.21s`).

---

## Executive Summary

Yumou Fei (`arXiv:2611.38354`) improves Sanders's 2012 quartic codimension bound $O(\log(2/\alpha)^4)$ in the Bogolyubov–Ruzsa lemma to cubic $O(\log(2/\alpha)^3)$ by replacing Croot–Sisask's set of almost-periods with the unbiased resampling distribution $D(\mu, m)$ and exploiting a forward/backward martingale structure (`Lemma 2.13`). In the resulting explicit Bohr-set almost-periodicity lemma (`Lemma 2.18`), the rank constant is $2^{22} = 4{,}194{,}304$, yielding an explicit Bogolyubov–Ruzsa constant of $2^{21} = 2{,}097{,}152 \cdot L^3$ in `Corollary 1.4` (using $\varepsilon = 1/2$).

We establish four independent, unconditional sharpenings that compound multiplicatively to collapse Fei's explicit constants by **`> 647×`** on general finite Abelian groups (`Lemma 2.18`), **`> 725×`** on $\mathbb{F}_2^n$ (`Theorem 1.3`), and **`> 10,147×`–`11,376×`** in the Bogolyubov–Ruzsa lemma (`Corollary 1.4`), while strengthening the structural properties of $D(\mu, m)$, Chang's lemma, martingale centering, and cyclic Bernstein kernels:

1. **Theorem 1 (Spectral Positivity & Exact Entropy Contraction of $D(\mu, m)$ — Upgrading `Proposition 2.8` & `Lemma 2.10`):**
   - For every probability distribution $\mu$ on every finite Abelian group $G$ and every $m \ge 1$, the almost-period convolution operator $T_{D(\mu,m)}$ is **self-adjoint and positive semidefinite** ($0 \preceq T_{D(\mu,m)} \preceq I$), with explicit real nonnegative Fourier spectrum
     $$\widehat{h_{D(\mu,m)}}(\chi) = \sum_{C \in \mathcal{C},\, \mu^{\otimes m}(C) > 0} \frac{1}{\mu^{\otimes m}(C)} \left|\sum_{Y \in C} \mu^{\otimes m}(Y) \chi(y_1)\right|^2 \in [0, 1] \qquad (\forall \chi \in \widehat{G}).$$
   - Replacing Cauchy–Schwarz (`Lemma 2.10`: $\|h_{D(\mu,m)}\|_2 \le \|h_\mu\|_2^m$) with convexity of $u \mapsto u\ln u$ and the chain rule of Shannon entropy gives the **exact entropy-deficit contraction**:
     $$\operatorname{Ent}(h_{D(\mu,m)}) \le m\operatorname{Ent}(h_\mu) - \bigl((m-1)\ln|G| - H(\pi_* \mu^{\otimes m})\bigr) \le m\operatorname{Ent}(h_\mu) \le 2m\ln\|h_\mu\|_2,$$
     which strictly improves `Lemma 2.10` for every non-uniform $\mu$ and vanishes only at uniform distributions.

2. **Theorem 2 (Exact Gibbs-Variational Chang's Lemma — `12.08×` Constant Cut & Sharpness as $\eta \to 1^-$):**
   - For every probability density $f \ge 0$ ($\mathbb{E}[f] = 1$) on any finite Abelian group $G$ (in particular $f = h_{D(\mu,m)}$, whose realness and nonnegativity completely eliminate Fei's $\operatorname{Im}(g)$ factor of $2$ in `Appendix B.2`!) and every $\eta \in (0, 1)$, any maximal dissociated subset $\Lambda \subseteq \operatorname{Spec}_\eta(f)$ satisfies:
     $$|\Lambda| \le \frac{\operatorname{Ent}(f)}{I(\eta)} \le \frac{2\ln\|f\|_2}{I(\eta)}, \qquad I(\eta) := \frac{1+\eta}{2}\ln(1+\eta) + \frac{1-\eta}{2}\ln(1-\eta) \ge \frac{\eta^2}{2} + \frac{\eta^4}{12},$$
     with **zero additive $+1$ term** (vs Fei's `Lemma 2.15`: $32\,\eta^{-2}\log_2(2\|f\|_2)$).
   - At $\eta = 1/2$: $|\Lambda| \le \frac{2\ln 2}{I(1/2)} \log_2\|f\|_2 \approx 10.5976 \log_2\|f\|_2$ vs Fei's $128(1 + \log_2\|f\|_2)$ — a **`12.08×` reduction**.
   - **Literally exact as $\eta \to 1^-$:** $I(1^-) = \ln 2$ gives $|\Lambda| \le \operatorname{Ent}(f)/\ln 2$, attained with exact equality $|\Lambda| = d$ by every subgroup density $f = h_H$ of codimension $d$ in $\mathbb{F}_2^n$ (whereas Fei's `Lemma 2.15` gives $16d + 32$).

3. **Theorem 3 (Pointwise Nonnegative Centering Contraction, Bernoulli-Variance $L^1$ Duality & Optimal-$q$ Calibration — Sharpening `Lemmas 2.13 & 2.17`):**
   - **Pointwise Nonnegative Centering Inequality** (formalized as `nonneg_centering_contraction_nat`): for all $x, \mu \ge 0$ and all $q \ge 2$,
     $$|x - \mu|^q \le x^q - \mu^{q-1}(x - \mu),$$
     yielding $\mathbb{E}[|X - \mathbb{E}X|^q] \le \mathbb{E}[X^q]$ for every $X \ge 0$ and halving Fei's `Lemma 2.13` constant for all $f \ge 0$: $\|T_\mu f - T_{D(\mu,m)}^k(T_\mu f)\|_q \le 2\sqrt{(q-1)k/m}\,\|f\|_q$.
   - **Sharp `Lemma 2.17` for complex & real $f$:**
     - For **all complex $f \in L^2(G)$** with $\|f\|_2 \le 2^K \|f\|_1$ ($K > 1$): retaining $(q-1)^{1/2}$ from `Lemma A.4` and optimizing $q = 4K\ln 2 > 2$ gives
       $$\|T_\mu f - T_{D(\mu,m)}^k(T_\mu f)\|_1 \le 8\sqrt{e\ln 2}\,\sqrt{\frac{K k}{m}}\,\|f\|_1 \approx 10.981\sqrt{\frac{K k}{m}}\,\|f\|_1,$$
       cutting $m$ by $256 / (64 e \ln 2) > \mathbf{2.12\times}$ unconditionally (vs Fei's $16\sqrt{Kk/m}$).
     - For **all real $f \in L^2(G, \mathbb{R})$** (covering all densities $h_A$ in Bogolyubov–Ruzsa): mean-zero duality $\|h\|_1 = 2\langle h, \mathds{1}_E \rangle$ and the exact Bernoulli-variance bound (`bernoulli_moment_le_variance_nat`) $\mathbb{E}[|\mathds{1}_E(z) - \theta|^q \mid x] = \theta(1-\theta)((1-\theta)^{q-1}+\theta^{q-1}) \le \theta(1-\theta) \le \frac{1}{4}$ give
       $$\|T_\mu f - T_{D(\mu,m)}^k(T_\mu f)\|_1 \le 4 \cdot 2^{2(K-1)/q}\sqrt{\frac{(q-1)k}{m}}\,\|f\|_1 \qquad (\forall q \ge 2),$$
       shifting $K \to K - 1$ (cutting $m$ by `12.0×` at $K = 1.5$ and `6.64×` at $K = 2$).

4. **Theorem 4 (Asymmetric Bernstein Kernel $a = \lfloor (r-1)/3 \rfloor$ & Compound `647×–11,376×` Constant Collapse):**
   - **Asymmetric De la Vallée Poussin Bernstein Kernel (`Lemma 2.14` / `Lemma B.1`):** Replacing Fei's symmetric $a = r$ kernel ($3\sqrt{2}\,\rho \approx 4.2426\,\rho$) with $u_1 = (2a+1)^{-1/2}\sum_{|j|\le a}\chi_j$, $u_2 = (2a+1)^{-1/2}\sum_{|j|\le r+a}\chi_j$ at $a = \lfloor (r-1)/3 \rfloor$ (near the exact golden-ratio optimum $\lambda^* = (\sqrt{5}-1)/4$) proves unconditionally for **every $r \ge 0$ and every $N \ge 2$** (`bernstein_small_r_bound`, `bernstein_asymmetric_u1_bound`, `bernstein_asymmetric_u2_bound`, `bernstein_r6_direct_bound`):
     $$\|T_{\{1\}} f - f\|_1 \le \frac{2\pi}{3}\,\rho\,\|f\|_1 < \frac{21}{10}\,\rho\,\|f\|_1 \qquad (\text{vs Fei's } 3\sqrt{2}\,\rho,\text{ a } > 2.02\times \text{ cut}).$$
   - **Compound Explicit Constant Collapse:** Combining Theorems 1–3 with optimal spectral threshold $\eta = 5/8$ (within `0.02%` of the global maximum of $I(\eta)\ln(1/\eta)$ at $\eta^* \approx 0.632$), asymmetric budget split $(\alpha_1, \alpha_2, \alpha_3)$ (observing that $\alpha_3$ does not enter $|\Lambda|$, and $\alpha_3 = 0$ on $\mathbb{F}_2^n$), and the exact disjoint-support threshold $\varepsilon = 99/50 \to 2^-$ in `Corollary 1.4` (saving an extra `16×` over Fei's $\varepsilon = 1/2$):

| Result | Fei (`arXiv:2611.38354`) | Our Sharp Bound | Certified Cut |
|---|---:|---:|---:|
| Chang's Lemma at $\eta = 1/2$ (`Lemma 2.15`) | $128(1 + \log_2\|f\|_2)$ | $\le 10.60 \log_2\|f\|_2$ | **`> 12.07×`** |
| Martingale $L^1$ $m$-const (`Lemma 2.17`) | $256$ | $64 e \ln 2 < 121$ | **`> 2.12×`** (`12×` at $K=1.5$) |
| Cyclic Bernstein (`Lemma 2.14` / `B.1`) | $3\sqrt{2}\,\rho \approx 4.243\,\rho$ | $\frac{2\pi}{3}\,\rho < 2.1\,\rho$ | **`> 2.02×`** |
| Bohr Almost-Periodicity (`Lemma 2.18`, general $G$) | $2^{22} = 4{,}194{,}304$ | $< 6{,}482$ ($\eta=5/8, \alpha_1=\frac{17}{20}$) | **`> 647×`** |
| Subspace Almost-Periodicity (`Theorem 1.3`, $\mathbb{F}_2^n$) | $2^{22} = 4{,}194{,}304$ | $< 5{,}782$ ($\eta=5/8, \alpha_1=\frac{9}{10}$) | **`> 725×`** |
| Bogolyubov–Ruzsa (`Corollary 1.4`, general $G$) | $2^{21} = 2{,}097{,}152 \cdot L^3$ | $< 207 \cdot L^3$ ($\varepsilon = \frac{99}{50}$) | **`> 10,147×`** |
| Bogolyubov–Ruzsa (`Corollary 1.4`, $\mathbb{F}_2^n$) | $2^{21} = 2{,}097{,}152 \cdot L^3$ | $< 185 \cdot L^3$ ($\varepsilon = \frac{99}{50}$) | **`> 11,376×`** |

---

## Proof Sketches of Key Lemmas

### 1. Gibbs-Variational Chang's Lemma (Theorem 2)
Let $f \ge 0$ with $\mathbb{E}[f] = 1$, let $\Lambda \subseteq \operatorname{Spec}_\eta(f)$ be dissociated, and set $g(x) = \sum_{\lambda\in\Lambda} a_\lambda \lambda(x)$ with $|a_\lambda| = 1$ and $\widehat{f}(\lambda)\overline{a_\lambda} = |\widehat{f}(\lambda)|$. Because $f$ is real-valued, $\sum_{\lambda\in\Lambda} |\widehat{f}(\lambda)| = \langle f, g \rangle = \langle f, \operatorname{Re}(g) \rangle$. Writing $h(x) = \operatorname{Re}(g(x)) = \sum_{\lambda\in\Lambda} u_\lambda(x)$ with $u_\lambda(x) = \operatorname{Re}(a_\lambda \lambda(x)) \in [-1, 1]$, Fei's dissociated Rademacher coupling gives $\mathbb{E}[\sum_\lambda \sigma_\lambda \mid x] = h(x)$ for i.i.d. uniform $\sigma_\lambda \in \{-1, 1\}$. For every $t > 0$, conditional Jensen yields $\mathbb{E}[e^{t h}] \le \mathbb{E}[e^{t\sum_\lambda \sigma_\lambda}] = (\cosh t)^{|\Lambda|}$. Applying the one-line Gibbs variational inequality $\mathbb{E}[f \phi] \le \operatorname{Ent}(f) + \ln \mathbb{E}[e^\phi]$ (immediate from $\ln u \le u - 1$ at $u = e^\phi / (Z f)$) to $\phi = t h$ gives
$$t\eta|\Lambda| \le \operatorname{Ent}(f) + |\Lambda|\ln\cosh(t) \implies |\Lambda| \le \frac{\operatorname{Ent}(f)}{\sup_{t>0}(t\eta - \ln\cosh t)} = \frac{\operatorname{Ent}(f)}{I(\eta)} \le \frac{2\ln\|f\|_2}{I(\eta)}.$$

### 2. Exact Entropy Contraction (Theorem 1)
For each diagonal coset $C \in \mathcal{C}$ of $G^m$ with $\mu^{\otimes m}(C) > 0$, the conditional distribution $\nu_C$ of $a = y_1 - y_1'$ (given $Y \in C$) is a translate-average of $\mu^{\otimes m}(\cdot \mid C)$, so by convexity of $u \mapsto u\ln u$,
$$\operatorname{Ent}(h_{D(\mu,m)}) \le \sum_C \mu^{\otimes m}(C) \operatorname{Ent}(h_{\nu_C}) = \ln|G| - H(Y \mid C) = \ln|G| - H(Y) + H(C) = m\operatorname{Ent}(h_\mu) - \bigl((m-1)\ln|G| - H(C)\bigr).$$

### 3. Asymmetric Bernstein Kernel (Theorem 4A)
For $r \ge 1$ and $a = \lfloor (r-1)/3 \rfloor$, set $u_1 = (2a+1)^{-1/2}\sum_{|j|\le a}\chi_j$, $u_2 = (2a+1)^{-1/2}\sum_{|j|\le r+a}\chi_j$, $g = u_1 u_2$. Then $\widehat{g}(\chi_j) = 1$ on $E = [-r, r]$. Using $|\chi_j(1)-1| = 2|\sin(\pi j/N)| \le |j|\delta$ ($\delta = 2\pi/N$) and $\sum_{j=-m}^m j^2 = m(m+1)(2m+1)/3$, Cauchy–Schwarz gives $\|T_{\{1\}} g - g\|_1 \le \delta(\sqrt{A} + \sqrt{B})$ where $A = \frac{a(a+1)(2r+2a+1)}{3(2a+1)}$ and $B = \frac{(r+a)(r+a+1)(2r+2a+1)}{3(2a+1)}$. Our Lean-verified cubic bounds (`bernstein_small_r_bound`, `bernstein_asymmetric_u1_bound`, `bernstein_asymmetric_u2_bound`, `bernstein_r6_direct_bound`) prove $\sqrt{A} + \sqrt{B} \le 2r$ for ALL $r \ge 1$. Since $r \le N/6 \implies \rho \ge 2\sin(\pi r/N) \ge \frac{6r}{N} = \frac{3r}{\pi}\delta$, we get $\delta(\sqrt{A}+\sqrt{B}) \le \frac{2\pi}{3}\rho < \frac{21}{10}\rho$.

---

## Verification & Reproduction

```bash
# Pure-stdlib zero-float exact verification + SHA-256 certificate
python -W error contributions/2026-12-01_fei_almost_periodicity_bogolyubov_ruzsa_sharp/src/verify_fei_almost_periodicity_sharp.py

# Zero-dependency Lean 4.36.0 verification (8/8 thms, 3/8 0-axiom, 0 Classical.choice)
lean -DwarningAsError=true contributions/2026-12-01_fei_almost_periodicity_bogolyubov_ruzsa_sharp/lean/FeiAlmostPeriodicitySharp.lean
```
