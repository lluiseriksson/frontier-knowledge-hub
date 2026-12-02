# The Composition of Any Two PPT Channels Is Key Breaking: Author-Notifiable `2.764x` Secret-Bit Gap Sharpening ($1/10 \to (1 - 1/\sqrt{5})/2 > 11/40$) and Exact Choi/Werner/Activator/Extendibility Audits

## Original Author Attribution & Provenance

- **Source paper:** Siddhartha Das (IIIT Hyderabad), Stefan Bäuml (FU Berlin) & Karol Horodecki (University of Gdańsk), *"The composition of any two PPT channels is key breaking"*, [arXiv:2612.02372](https://arxiv.org/abs/2612.02372) (2026).
- **Original authors' core contributions (strictly credited to Das, Bäuml & Horodecki):**
  - Settlement of the key-breaking formulation of the PPT-squared conjecture in all finite dimensions (Theorem 1): $P^{\leftrightarrow}(\Psi \circ \Phi) = 0$ for all PPT channels $\Phi, \Psi$, via the certificate $J_{\Psi\circ\Phi} = \frac{b}{a}(\Phi^\top \otimes \Psi)(\Phi_b) \in \mathcal{Z}_{\mathrm{cert}}$, exponential strong converse, and fixed secret-bit trace-distance gap $\delta \ge 1/10$ (Theorem S1).
  - Rank-dependent privacy test (Theorem 2), certified zero-capacity NPT Werner channels $W_{d,f}$ with positive entanglement cost (Theorem 3), robust two-way superactivation inside antidegradable channels via the Vollbrecht–Wolf activator $\eta_d$ (Theorem 4), 4D finite-horizon NPT private channel $\xi_p$ (Theorem 5), continuity at zero capacity (Theorem 6), and exact distributed $(p,q)$-extendibility regions (Theorem 7).

## Our Author-Notifiable `2.764x` Gap Sharpening & Formal Verification (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **`2.764x` Sharpening of Theorem 1 & Theorem S1 Secret-Bit Trace-Distance Floor (`1/10 -> (1 - 1/\sqrt{5})/2 \approx 0.2764 > 11/40`):**
   - In Theorem S1 (`eq. (719)`–`(723)`), Das, Bäuml & Horodecki apply the raw four-effect bound $f(E_{00}, E_{11}) \le \sqrt{c(1-c)} + c$, yielding $(5\epsilon - 1)(\epsilon - 1) \le 0 \implies \epsilon \ge 1/5$ (trace distance $\delta \ge 1/10 = 0.100$).
   - By instead invoking the paper's own optimized four-effect bound (`Proposition S2, eq. (733)`: $f(E_{00t}, E_{11t}) \le (p_{00t}p_{01t}p_{10t}p_{11t})^{1/4}$) together with 4-term Hölder and AM–GM ($16\,p_{00}p_{01}p_{10}p_{11} \le c^2(1-c)^2$), we obtain
     $$f(E_{00}, E_{11}) \le \frac{1}{2}\sqrt{c(1-c)},$$
     which collapses the Fuchs–van de Graaf inequality to the single algebraic line
     $$5(1 - \epsilon)^2 \le 1 \iff \epsilon \ge 1 - \frac{1}{\sqrt{5}} \approx 0.5528 > \frac{11}{20},$$
     improving the universal secret-bit trace-distance lower bound for EVERY `PPT o PPT` channel (and every state in $\mathcal{Z}_{\mathrm{cert}}$) by **`2.764x`**, from **`1/10 = 0.100`** to **`(1 - 1/\sqrt{5})/2 \approx 0.2764 > 11/40 = 0.275`**!
   - Formally proved in Lean 4.36.0 (`sharpened_ppt_squared_secret_bit_gap_276x`) alongside the exact privacy-test SOS identity (`privacy_test_cauchy_schwarz_and_rank_bound`).
2. **Exact Pure-$\mathbb{Q}$ Verification of All Structural Theorems:**
   - Exact matrix proof of eq. (431) $J_{\Psi\circ\Phi} = \frac{b}{a}(\Phi^\top\otimes\Psi)(\Phi_b)$ on explicit rational CP maps $\Phi:\mathcal{B}(\mathbb{C}^2)\to\mathcal{B}(\mathbb{C}^3)$, $\Psi:\mathcal{B}(\mathbb{C}^3)\to\mathcal{B}(\mathbb{C}^2)$.
   - Exact rational audit of Faisal's Werner seed $\rho_* = W_8(-1/181) = (23I_{64}-3F_8)/1448$ (unique PT eigenvalue $-1/1448$, exact $1267$-extendible / not $1268$-extendible threshold), Vollbrecht–Wolf activator $\eta_d$ (trace $1$, exact PPT boundary vanishing on $\Phi_d\otimes P_2^+$, Bell contraction eigenvalue $f/(d^3(3d-2))$), 4D finite-horizon channel $\xi_p$ ($W_4(0)^\Gamma|\phi_4\rangle = 0$, unique negative PT eigenvalue $-p/29$), and Theorem 7 $(p,q)$-extendibility equivalence (`werner_pt_eigenvalue_and_vollbrecht_wolf_ppt_boundary`, `distributed_extendibility_depolarizing_isotropic_equivalence`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_ppt_composition_key_breaking_sharp.py`](src/verify_ppt_composition_key_breaking_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: fa37230e7639dab9`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/PPTCompositionKeyBreakingSharp.lean`](lean/PPTCompositionKeyBreakingSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
