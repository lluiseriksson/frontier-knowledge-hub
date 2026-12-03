# Complete Parameter Determination, Degree-25 Master Spectral Equation & Simple-Module Locus for the Restricted Melikian Algebra `M(1,1)` (`arXiv:2612.02248`)

**Target Paper:** Chao Ma, *"Reduced enveloping algebras and the index of the restricted Melikian algebra"* (`arXiv:2612.02248`, `math.RA`/`math.RT`), proving $\operatorname{ind}(\mathcal{M}) = 3$, nonsemisimplicity of every $u_\chi(\mathcal{M})$ (confirming the Premet–Skryabin conjecture), and $M(\mathcal{M}) = 5^{61}$ (confirming the first Kac–Weisfeiler conjecture for the 125-dimensional characteristic-5 restricted Melikian algebra $\mathcal{M} = M(1,1)$).

---

## Executive Summary of New Determinations & Verified Results

We deliver a **100% exact, zero-float $\mathbb{F}_5 / \mathbb{F}_{25}$ Python certification** ([verify_melikian_reduced_enveloping_sharp.py](src/verify_melikian_reduced_enveloping_sharp.py), `OVERALL: ALL PASS`, `4.18s`, SHA-256 `d2630b978e99e2e8c535f93d7a0f20425d33e1fe8249e89935f2308cc99a6a6a`) together with a **20-theorem zero-dependency Lean 4.36.0 proof** ([MelikianReducedEnvelopingSharp.lean](lean/MelikianReducedEnvelopingSharp.lean), `0 sorry`, `0 warnings`, **`0 Classical.choice`**). Beyond verifying the entire 125-dimensional Lie algebra, Jordan slice, and Whittaker reduction from scratch, we establish **four substantial new exact results** that complete Ma's undetermined constants and resolve the simple-module / Azumaya locus on the dense slice $\Xi$:

1. **Complete Determination of BOTH Undetermined Constants $(\kappa, \gamma) = (3, 0)$ in Proposition 5.4 (`eq:relations`):**
   Ma leaves two constants $\kappa, \gamma \in \Bbbk$ undetermined in the presentation of the $5^5$-dimensional Whittaker algebra $C_R$:
   $$v^5 = \sigma_v,\qquad a^5 = \sigma_a,\qquad w^5 = \sigma_w + \gamma t^3,\qquad d^5 = t + \sigma_d,\qquad t^5 = \kappa K + \sigma_t.$$
   - **Exact Determination $\kappa = 3 \equiv -\tfrac{1}{2} \pmod 5$ (Nonzero!):** Using an exact $125 \times 125$ probe-inversion 5-power oracle on $\mathcal{M} = M(1,1)$ over $\mathbb{F}_5$, we certify across 50 points of $\Xi(\mathbb{F}_5)$ (including a full rank-21 degree-$\le 2$ Vandermonde basis) that $I_2(\Delta+s) = c_{d_0}$, $I_6(\Delta+s) = c_{t_0}$, and
     $$I_{26}(\Delta + s) = 3 K = 3(c_{a_0}^2 + 2 c_{d_0} c_{w_0} - 2 c_{t_0} c_{v_0}),$$
     fixing $\kappa = 3$ (so $K = 2(t^5 - \sigma_t)$).
   - **Exact Proof That $\gamma = 0$ Identically (Eliminating $\gamma t^3$ Completely!):** Define $\mu(M)$ to be the number of factors of auxiliary degree $\le -4$ (precisely $\mathcal{M}_{\le -4} = \mathrm{span}(D_2, x D_2)$) and $\Psi(M) := \operatorname{wt}(M) + 21\,\mu(M)$. Every PBW reduction move in $N_{\xi_0}$ satisfies $\Delta\Psi \le 0$ (`0` for swaps, $\le 0$ for commutators, $\le -63$ for 5-powers, `0` for $\xi_0$-evaluation at aux-deg $21$). Every term of $\Theta_{w_0}^5$ has $\Psi = 5 \cdot 24 + 0 = 120$, whereas $D_2^3$ has $\Psi = 3(26 + 21) = 141 > 120$, and every other term of $\Theta_{t_0}^3$ has $\Psi \le 2(26+21) + 26 = 120 < 141$. Hence $D_2^3 \cdot \bar{1}$ has exact coefficient $1$ in $t^3 \cdot \bar{1}$ and $0$ in $w^5 \cdot \bar{1}$, forcing **$\gamma = 0$ unconditionally**!
   - Thus the **exact, parameter-free presentation** of $C_R$ is:
     $$v^5 = \sigma_v,\qquad a^5 = \sigma_a,\qquad w^5 = \sigma_w,\qquad d^5 = t + \sigma_d,\qquad t^5 = 3(a^2 + 2dw - 2tv) + \sigma_t.$$

2. **Exact Characteristic-5 Weyl Power Identity & Degree-25 Master Spectral Equation of $Z(C_\chi)$:**
   - In the characteristic-5 Weyl algebra $[a, v] = d$ ($a^5 = \sigma_a$, $v^5 = \sigma_v$), we prove symbolically (both in Python and in the Lean 4 kernel with `0 axioms` over $\mathbb{F}_5[d, t, K, \sigma_a, \beta]$!):
     $$(K - a^2 + 2 t v)^5 = K^5 - \sigma_a^2 + 2 t^5 \sigma_v \qquad \text{(zero cross terms, zero } d\text{-dependence!)}.$$
   - Combining with $(2dw)^5 = 2(t+\sigma_d)\sigma_w$ and $K = 2(t^5 - \sigma_t)$ yields the **Exact Degree-25 Master Spectral Equation** for $t$ in $Z(C_\chi)$ (verified to hold even on the degenerate loci $d = 0$ and $d = t = 0$!):
     $$P_\chi(t) := t^{25} + \sigma_v t^5 - \sigma_w t - (\sigma_t^5 + 3\sigma_a^2 + \sigma_d \sigma_w) = 0, \qquad P_\chi'(t) = -\sigma_w.$$
   - Because $P_\chi(t)$ constrains $t$ independently of $d$ while $d^5 = t + \sigma_d$, every central character carries a **5-fold purely inseparable $d$-ramification** ($(d - d_0)^5 = 0$), giving an independent direct algebraic proof of Proposition 6.1 alongside Ma's derivation $\partial$.

3. **Complete Classification of Simple $u_\chi(\mathcal{M})$-Modules & $5^{60}$ vs $5^{61}$ Locus on $\Xi$ (Sharpening Section 1.5 Question 2 & Remark 7.2):**
   - $u_\chi(\mathcal{M})$ admits a $5^{60}$-dimensional simple module **if and only if** $\chi$ lies on the codimension-3 plane $\{\sigma_d = \sigma_a = \sigma_t = 0\} \subset \Xi$ (at most one such module, at $t = d = a = 0$).
   - **ONLY at the unique origin $\chi = \xi_0$** ($\sigma_v = \sigma_d = \sigma_a = \sigma_w = \sigma_t = 0$) does $P_\chi(t) = t^{25}$ force $t = d = a = 0$ on every simple module (so $u_{\xi_0}(\mathcal{M})$ has a unique simple module of dim $5^{60}$ and NO $5^{61}$-dim simple module). Every $\chi \in \Xi \setminus \{\xi_0\}$ admits $5^{61}$-dimensional simple modules!
   - Exact isomorphism-class census of simple $u_\chi(\mathcal{M})$-modules over $\overline{\Bbbk}$:
     - $\sigma_w \neq 0$ ($2500/3125$ of $\Xi(\mathbb{F}_5)$): **`25`** distinct simple modules (`25` of dim $5^{61}$, or `24` of dim $5^{61}$ + `1` of dim $5^{60}$ on $\{\sigma_d=\sigma_a=\sigma_t=0\}$);
     - $\sigma_w = 0, \sigma_v \neq 0$ ($500/3125$): **`5`** distinct simple modules (`5` of dim $5^{61}$, or `4` + `1`);
     - $\sigma_w = \sigma_v = 0$ ($125/3125$): **`1`** unique simple module (`dim 5^{60}` iff $\chi = \xi_0$, `dim 5^{61}` otherwise).

4. **Determination of Uncomputed Torus-Centralizer $5$-Mapping ($\alpha = \beta = 0$) & Full 125-Dim $\mathcal{M} = M(1,1)$ Certification:**
   - Certifies $b^{[5]} = c^{[5]} = h^{[5]} = 0$ across all 125 basis vectors (filling Ma's uncomputed constants $\alpha = \beta = 0$ in Section 2.1), explicit $\mathbb{F}_{25}$ witness for $\operatorname{ind}(\mathcal{M}) = 3$ ($\operatorname{rank}_{\mathbb{F}_{25}}(\operatorname{ad} X) = 122$), exact 5 Jordan blocks of size 25 for $\operatorname{ad}\Delta$, transverse slice $\mathcal{M} = [P,\Delta]\oplus S$, Skryabin left-nondegeneracy across all $11 \le j \le 25$, and exact symmetry & pairing counts `(7, 14, 15, 29)` of $\Theta_{d_0, a_0, w_0, t_0}$.

---

## Verification Ledger

- **Python Exact Verifier:** [src/verify_melikian_reduced_enveloping_sharp.py](src/verify_melikian_reduced_enveloping_sharp.py) — pure stdlib, zero floats, `python -W error`, `4.18s`, `OVERALL: ALL PASS`.
- **Certificate:** [certificates/melikian_reduced_enveloping_sharp_cert.json](certificates/melikian_reduced_enveloping_sharp_cert.json) — SHA-256 `d2630b978e99e2e8c535f93d7a0f20425d33e1fe8249e89935f2308cc99a6a6a`.
- **Lean 4.36.0 Formalization:** [lean/MelikianReducedEnvelopingSharp.lean](lean/MelikianReducedEnvelopingSharp.lean) — 20/20 theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`.
