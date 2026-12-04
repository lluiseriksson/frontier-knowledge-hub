# Audit & Constructive Formalization — `arXiv:2612.05905`

- **Target paper:** Julio Backhoff, Armand Ley, and Clara Unterberger, *"On propagation of (strong-)convexity by real martingale diffusions"* (`arXiv:2612.05905`, `math.PR`, December 2026)
- **Audit Scope:** Full line-by-line inspection of source `finale_version.tex` (1,609 lines), exact pure-stdlib rational (`Fraction` / `int`) certification, and 20-theorem constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Verified Findings & Errata

### Finding F1 — Undefined $p = 1$ Doob Maximal Bound in Proof of Lemma 2.5 (Line 417)
- **Statement vs proof mismatch:** Lemma 2.5 (`lem:formula_explicit_res`, lines 399–404) explicitly allows all $p \ge 1$. At line 417 in the proof, the authors bound $\sup_{s\le t} |M_s^x|^p$ by applying Doob's maximal inequality literally with factor $\bigl(\frac{p}{p-1}\bigr)^p$, which divides by zero / diverges at $p = 1$ (where Doob's $L^1$ inequality fails with any linear constant).
- **Constructive repair:** Since $1 + |u| \le \tfrac{3}{2} + \tfrac{1}{2} u^2 \le 2(1 + u^2)$ (`T2`–`T3`: universal $2|u| \le 1 + u^2$), any $1$-growth function satisfies $p' = 2$-growth, reducing $p = 1$ to $p' = 2$ with finite Doob constant $(2/(2-1))^2 = 4$ and $\lambda > C_4$ ($C_{2p'}$).

### Finding F2 — Two Proof Defects in Corollary 2.7 (`cor:strong_convexity`, Lines 504–505)
1. **Broken decomposition (line 504):** The proof writes
   $$f - \mu c(t)\frac{x^2}{2} = f - \Psi_{\mu c(t)} = (f - \Psi_\mu) + (\Psi_\mu - \Psi_{\mu c(t)})$$
   instead of $P_t f - \Psi_{\mu c(t)} = (P_t f - P_t \Psi_\mu) + (P_t \Psi_\mu - \Psi_{\mu c(t)})$. Apart from omitting $P_t$, the printed second summand $(\Psi_\mu - \Psi_{\mu c(t)})'' = \mu(1 - c(t))$ is strictly **concave** whenever $c(t) > 1$ (which occurs in Corollary 2.7(3) whenever $\rho > 0, t > 0$).
2. **Extraneous factor $\mu$ (line 505):** The proof of item (2) asserts $c(t) \ge \mu \frac{\inf \sigma^2}{\sup \sigma^2}$, multiplying again by $\mu$ in item (1) to yield $\mu^2 \frac{\inf \sigma^2}{\sup \sigma^2}$ rather than $\mu \frac{\inf \sigma^2}{\sup \sigma^2}$ whenever $\mu \neq 1$.

### Finding F3 — Time-Horizon Scaling Error in Proposition 3.4 Step 2 (Line 1407) & Proof Guards
- **Line 1407 (`prop:propagate_inhomo_strong`):** Defines $\rho_k := n \int_{(k-1)/n}^{k/n} \rho(t)\,dt$ and sums $\sum_{i=1}^n \frac{1}{n}\rho_i$, omitting the horizon $T$ throughout. For non-unit $T \neq 1$, $\sum_{i=1}^n \frac{1}{n}\rho_i = \int_0^1 \rho(t)\,dt \neq \int_0^T \rho(t)\,dt$ (for $\rho(s)=s$, off by factor $T^2$). Repair: $\rho_k := \frac{n}{T}\int_{(k-1)T/n}^{kT/n}\rho(t)\,dt$ with weights $T/n$.
- **Additional localized manuscript typos noted:** Line 330 (`(x_k) \to y` instead of `x` and $M_{t_k}^x$ vs $M_t^{x_k}$), line 570 (`lem:case_equal_one` omits $\lambda > \rho/2$), line 1180 ($Z_n^x$ uses $M^x$ instead of $M^{(n),x}$ inside $\exp(-A_{T,n})$), line 1229/1234 ($T \leftrightarrow t$), and line 1460 ($dx$ instead of $ds$).

---

## Certified Mathematical Results
1. **Erlang Stage Moments & Resolvent Amplification (`T10`–`T11`):** Constructive Bernoulli amplification $(1 + x)^n \ge 1 + nx$, monotone convergence of $(1 - r/(2n))^{-n}$, and Gamma stage variance identity.
2. **Exact Moreau Envelope Parameter Attenuation (`T12`–`T13`):** Universal square completion $(1 + \lambda\mu)(\lambda\mu y^2 + (y-x)^2) = \lambda\mu x^2 + ((1+\lambda\mu)y - x)^2$, certifying parameter $\frac{\mu}{1 + \lambda\mu}$.
3. **Time-Inhomogeneous Factorization & Convex Order Comparison (`T14`–`T20`):** Homogeneous variance Grönwall rearrangement, separable Lemma 3.1 multiplicative ratio cancellation, Eq. (3.11) Riemann sum cancellation, Remark 3.5 second-derivative Itô identity, discrete symmetric kernel convexity preservation, and quadratic / $|\cdot|$ convex-order monotonicity under ordered volatilities.

---

## Verification Evidence
- **Zero-float Python verifier:** `src/verify_martingale_diffusion_convexity.py` (`python -W error`) -> `OVERALL: ALL PASS`, `ELAPSED_MS: 16`, SHA-256 `e787fb300e88242e821a33f91090a4b784dd0684f33952ca5833c02fc0b0bc1f`.
- **Lean 4.36.0 proof:** `lean/MartingaleDiffusionConvexity.lean` (`lean -DwarningAsError=true`) -> 20/20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
