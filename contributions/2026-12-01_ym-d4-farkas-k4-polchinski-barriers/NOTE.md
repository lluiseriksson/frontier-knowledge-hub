# Universal Farkas No-Go for Character-Positive $\mathrm{SU}(N\ge 5)$ Actions & Heat-Kernel Escape, Cubic-Free $K_4$ 2-Loop Sunset Absorption & Balaban Exponent Upgrade, Non-Flat O'Neill Center-Vortex Invariance, and Antipodal Cut-Locus Obstruction of Lie-Group Polchinski–BBD Flow

**Standalone Repository:** [`lluiseriksson/ym-d4-farkas-k4-polchinski-barriers`](https://github.com/lluiseriksson/ym-d4-farkas-k4-polchinski-barriers)  
**Verification:** Lean 4.36.0 `9/9` (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`) + AST-pure zero-float $\mathbb{Z}/\mathbb{Q}$ `8/8` certs (`SHA256-16: b90f74689ab456ad`) + `5/5` adversarial `pytest`.

---

## Verified Breakthroughs & Obstructions

1. **Universal Farkas Impossibility Theorem ($N \ge 5$) & Heat-Kernel Escape (`CERT-1`, `CERT-2`, Lean Thms 1–3):**
   - Exact universal Casimir identity $\gamma_1(S_R) = \frac{N(C_2(R)-N)}{2}$ and second-lowest Casimir Lemma $C_2(R) \ge C_2(\Lambda^2) = \frac{2(N-2)(N+1)}{N} > N \implies \gamma_1(S_R) \ge \frac{N^2-2N-4}{2} > 0$.
   - Universal rational Farkas certificate $(1, \frac{1}{2})$: $N\cdot\operatorname{Hess} S(\zeta_N I_N) + \frac{1}{2}\gamma_1(S) \ge \frac{\sqrt{5}-2}{4} > \frac{1}{20} > 0$ for EVERY $N \ge 5$ and EVERY character-positive linear action (whereas $\mathrm{SU}(4)$ admits $\lambda \in (0, \frac{3}{5}]$).
   - Boltzmann-level character-positive heat kernel $K_t(U)$ escapes the barrier on $\mathrm{SU}(5)$ for all $\beta > 2.3699$ with $0.000\%$ overshoot of $C_V^{\mathrm{dual}}$.
2. **Cubic-Free $K_4$ 2-Loop Sunset Absorption & Balaban Exponent Upgrade (`CERT-3`–`CERT-5`, Lean Thms 4–7):**
   - $F_2(K_4, V_{\mathrm{ext}}) = \frac{(N^2-1)(3N^2-8N+3)}{128}$, $F_2(K_4, S_W) = \frac{(N^2-1)(2N^2-9)}{64N}$ (`T_path == T_star`, cubic sunset $+\frac{1}{32}N(N^2-1)$ algebraically absorbed into local tadpoles; 10-digit $\mathrm{SU}(2)$ match).
   - Global non-linear coercivity SOS $\sum d_{\mathrm{HS}}(U_t, I)^2 \equiv x^\top H_{\mathrm{path}} x \ge \frac{7}{12}\sum \|x_i\|^2$ ($LDL^\top$ diag $\frac{17}{12}, \frac{17}{12}, \frac{1}{204}$), upgrading large-field suppression from $\exp(-c/g^{2/3})$ ($\mathbb{Z}^4$ $B_2$) to $\exp(-c/g)$ ($K_4$ $T_{\mathrm{path}}$) and expanding $g_{\mathrm{small}}$ by $16{,}200\times$–$78{,}300\times$.
3. **Center-Vortex Invariance & Non-Flat O'Neill Minima (`CERT-6`, Lean Thm 8):**
   - $\operatorname{Ric}_{\mathrm{BE}}^{\mathrm{phys}}(z\cdot U) \equiv \operatorname{Ric}_{\mathrm{BE}}^{\mathrm{phys}}(U)$ for all center flips $z \in Z(\mathrm{SU}(N))^{|E|}$; exact rational non-flat $K_4$ spectra $\frac{41}{20}$ ($M_{\mathrm{root}}$, $\beta_c = 0.9918$) and $\frac{7}{3}$ ($M_{\mathrm{full}}$, $\beta_c = 1.8744$, $4.073\times$ over $P$).
4. **Antipodal Cut-Locus Burgers-Shock Obstruction & 4D $\mathbb{Z}_2|\mathrm{SO}(3)$ No-Go (`CERT-7`, `CERT-8`, Lean Thm 9):**
   - Polchinski–BBD flow beats Holley–Stroock by $400\times$–$2000\times$ at intermediate $\mathrm{SU}(3)$ ($\beta = 6$–$10$), but hits a cut-locus caustic at $-I$ ($t_*=\frac{\pi}{4\beta}$, $m_{\mathrm{worst}} \sim -\frac{1}{3}\beta^2$), forcing $\frac{\log C_{\mathrm{BBD}}}{\beta} \to \frac{8}{3} > 2$ ($\mathrm{SU}(2)$) and $\frac{16}{9} > \frac{3}{2}$ ($\mathrm{SU}(3)$).
   - Conditional $\mathbb{Z}_2|\mathrm{SO}(3)$ fails via $\mathrm{SO}(3)$ cusp ($\beta=\sqrt{2}$), $e^{-\beta}$ $K_4$ vortex collapse, and first-order 4D $\mathbb{Z}_2$ deconfinement at $\beta_*^{\mathbb{Z}^4} \approx 0.97$ and $\beta_*^{D_4} \approx 0.63$.

## Epistemic Scope

Does **not** solve the 4D continuum Yang–Mills Millennium Problem; motivates cut-locus-immune local/Lyapunov CGWW functional inequalities for Cycle #4.
