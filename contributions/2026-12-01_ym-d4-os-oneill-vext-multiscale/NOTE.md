# Time-Zero OS-RP Index-4 $D_4$ Block-Spin RG, Zero-Cubic $K_4$ BCH & Double-Trace $V_{\mathrm{ext}}$ Anatomy, Universal O'Neill–Faddeev–Popov Gauge-Orbit Curvature, and Multiscale Rescaled CS-RG Continuum Convergence

**Standalone Repository:** [`lluiseriksson/ym-d4-os-oneill-vext-multiscale`](https://github.com/lluiseriksson/ym-d4-os-oneill-vext-multiscale) (Tectonic PDF 105.3 KB)  
**Verification:** Lean 4.36.0 `15/15` (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, 9 literally 0-axiom) + AST-pure zero-float $\mathbb{Z}/\mathbb{Q}$ `8/8` certs (`SHA256-16: 1fc9fb6b76a3bc0e`) + `5/5` adversarial `pytest`.

---

## Verified Theorems & Falsifications

1. **100% Exact Time-Zero OS-RP Index-4 Block-Spin Map $Q^{\mathrm{OS}}$ (`CERT-1`, `CERT-2`, Lean Thms 1–2):**
   - Averaging spatial coarse links ($w_0 = 0$) over the 4 equatorial paths inside $x_0 = \mathrm{const}$ while keeping 6-path octahedra on $w_0 \neq 0$ eliminates Cycle #1's on-plane midpoint obstruction (`0` violations across $\Lambda_+ = \{x_0 \ge 0\}$, `6/6` straddling midpoints on $x_0=0$), preserves exact gauge covariance, upgrades rank to $\operatorname{rank}(Q^{\mathrm{OS}}(0)) = 7$ and **full generic rank $12$**, gives purely integral 38-mode $p=0$ spectrum $\{4^4,8^{23},10^3,12^5,16^3\}$ ($\operatorname{Tr} = \frac{1147}{240} < \frac{245}{48}$) with BZ gap $3.4674 > 0$, and exact $\mathbb{Q}$ Schur RG $S_{\mathrm{eff}}^{\mathrm{OS},\mathrm{hyd}}(p) = 16(M_E+M_B) + \frac{1}{81}[(36|\mathbf{p}|^2-22p_0^2)M_E+(50|\mathbf{p}|^2-8p_0^2)M_B] + O(|p|^6)$ with exact $O(p^2)$ $\mathrm{SO}(4)$, exact $O(p^4)$ $\mathrm{SO}(3)\times\mathbb{Z}_2$, and exact on-shell light-cone cancellation $-(36+22)+(50+8)=0$.
2. **Zero-Cubic $K_4$ BCH & Pure Double-Trace $V_{\mathrm{ext}}(e^Z)$ (`CERT-3`, Lean Thms 3–5):**
   - $K_4$ path tree $T_{\mathrm{path}}$ (`(2,2,0)`) makes the entire coarse cell identically cubic-free for every $\mathrm{SU}(N)$, whereas every spanning tree of $\mathbb{Z}^4$ $B_2$ obeys $n_3 + 2n_4 = 3 + n_1 \ge 3$.
   - Bernoulli cumulant vanishing $\int_0^1 \frac{\kappa_4(t)}{t(1-t)}dt = \int_0^1 \frac{\kappa_6(t)}{t(1-t)}dt = 0$ annihilates single-trace $\operatorname{Tr}(Z^4)$ and $\operatorname{Tr}(Z^6)$ in $V_{\mathrm{ext}}(e^Z)$ for all $N \ge 2$, leaving pure double-trace $-\frac{1}{48N}(\operatorname{Tr} Z^2)^2$.
3. **Wall #3 $V_{\mathrm{ext}}$ Anatomy (`CERT-4`, `CERT-5`, Lean Thms 6–8):**
   - **Honest falsification:** $C_V^{\mathrm{ext}}(\beta) = \frac{N^2-1}{2}[1 + \frac{N(N^2-4N+1)}{12\beta} + O(\beta^{-2})]$ flips positive at $N \ge 4$, causing growing 1-plaquette $C_V$ overshoot and rightward Fisher-zero shift; $V_{\mathrm{ext}} \equiv S_W$ identically on $\mathrm{SU}(2),\mathrm{SU}(3)$.
   - Exact center-vortex energy $V_{\mathrm{ext}}(\zeta_N^k I_N) = \frac{2}{N}\sum_{m=1}^{N-1}\frac{1-\cos(2\pi mk/N)}{m} \sim \frac{2\operatorname{Cin}(2\pi)}{N}$ ($O(N)$ larger than Wilson), coercivity $V_{\mathrm{ext}} \ge \frac{2}{N-1}S_W$, unconditional $D_4$ hypercube chessboard RP ($L^4$ tiles, 32 face-only triangles/tile), strict character positivity, and strict sub-Casimir $k$-string binding across all $\beta > 0$.
4. **Universal O'Neill–Faddeev–Popov Gauge-Orbit Curvature (`CERT-6`, Lean Thms 9–10):**
   - $\operatorname{Ric}_{\mathrm{BE}}^{\mathrm{phys}} = \operatorname{Ric}_M - \operatorname{Hess}_M(\frac{1}{2}\log\det'\Delta_U^{\mathrm{adj}}) = \operatorname{Ric}_P + 2\|A_X\|_{\mathrm{HS}}^2 + \|T_{(\cdot)}X\|_{\mathrm{HS}}^2 \ge \operatorname{Ric}_P$ unconditionally, overcoming negative FP Hessian ($-\frac{3}{4}$ on $K_4$ from diamagnetic positivity), giving single-plaquette $\beta_c(M) = 3\sqrt{3}$ and infinite-volume 4D survival (`1.678 Ric_P` on $\mathbb{Z}^4$, `1.196 Ric_P` on $D_4$).
5. **Multiscale Rescaled CS-RG Continuum Convergence (`CERT-7`, `CERT-8`, Lean Thms 11–15):**
   - Under asymptotic freedom $\gamma_k \ge c_0(k+k_0)$, cubic ($p=3/2$), quartic SW ($p=2$), and $\gamma_k$-weighted sextic CS tails ($p=2$) converge uniformly as $K_{\mathrm{UV}} \to \infty$, giving $\prod(1-\mathrm{drift}_k) > \frac{3}{4}$ for $D_4$ MK ($k_0 = 12$).

## Epistemic Scope

Does **not** solve the 4D continuum Yang–Mills Millennium Problem; bridging the finite intermediate-coupling window $g_* < g < g_{\mathrm{BE}}$ and proving non-Abelian small-field/large-field stability inside Combes–Thomas hypotheses across all scales remain open.
