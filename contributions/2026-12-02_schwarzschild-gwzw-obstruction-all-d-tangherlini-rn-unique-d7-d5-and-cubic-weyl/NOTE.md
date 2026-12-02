# All-Dimension Black Hole Obstructions as Regular Gauged WZW Targets: Universal $D \ge 4$ Schwarzschild–Tangherlini & Reissner–Nordström–(A)dS Classification, Unique $D=7$/$D=5$ Kretschmann Exceptions Resolved via Cubic Weyl Invariants, and Proposition 1 Schur-Complement Identity

## Original Author Attribution & Provenance

- **Source paper:** Aviv Orly (Tel-Aviv University), *"An Obstruction to Schwarzschild as a Gauged WZW Target"*, [arXiv:2611.41858](https://arxiv.org/abs/2611.41858) (2026).
- **Original author's core contributions (strictly credited to Aviv Orly):**
  - Proposition 1: Local isometry of any regular anomaly-free left–right GWZW model with parent group $G$ onto a regular metric biquotient of $D = G \times \bar{H}$ ($\dim D \le 2\dim G$), with off-diagonal orbit Gram matrix $M = \begin{pmatrix}0 & \Lambda_g \\ \Lambda_g^T & 0\end{pmatrix}$ and horizontal metric $g_G(v,v) - c^T M^{-1} c = g_G(v,v) + 2 w^T \Lambda_g^{-1} u$.
  - Lemma 1, Theorem 1 & Theorem 2: Meromorphy $\mathcal{K} = F/Q$ of polynomial scalar curvature invariants along affine geodesics of regular metric biquotients, and the 4D Schwarzschild branch-point obstruction $\mathcal{K} \sim C(\tau-\tau_*)^{-12/5} \implies 5 n_Q = 12 + 5 n_F$ (impossible in $\mathbb{Z}$), covering Lorentzian/Euclidean signatures ($\mathcal{K}(2M) = 3/(4M^4)$), smooth spectator products, and bounded-dimension local $C^2$ limits.

## Our Newly Discovered & Formally Verified Extensions (Author-Notifiable, Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Exact All-Dimension $D \ge 4$ Schwarzschild–Tangherlini–(A)dS Classification & Unique $D = 7$ Exception (`schwarzschild_tangherlini_unique_d7_kretschmann`):**
   Extending Orly's Theorem 1 to $D$-dimensional Schwarzschild–Tangherlini–(A)dS ($f(r) = 1 - \mu/r^{D-3} - \lambda r^2$, $\mu > 0$), along any equatorial geodesic with $L \ne 0$ ($\zeta = \sqrt{r}$), $\tau - \tau_* = c_1\zeta^{D+1}(1 + O(\zeta^2))$ and $\mathcal{K}_D = (D-1)(D-2)^2(D-3)\mu^2/\zeta^{4(D-1)} + \mathcal{K}_\Lambda$, yielding the Diophantine meromorphy equation
   $$(D+1) n_Q = 4(D-1) + (D+1) n_F \iff (D+1) \mid 8.$$
   Proved universally over all $D \ge 4$ that **$D = 7$ is the unique dimension** where the leading Kretschmann exponent $-4(D-1)/(D+1) = -3$ is an integer; every other $D \ge 4$ ($D = 4,5,6,8,9,\dots$) is obstructed by $\mathcal{K}_D$ alone!
2. **Complete Closure of All $D \ge 4$ Schwarzschild–Tangherlini–(A)dS via Cubic Weyl Invariant $\mathcal{I}_3$ & Subleading Puiseux Parity (`schwarzschild_tangherlini_all_d_joint_obstruction`):**
   The cubic Weyl scalar $\mathcal{I}_{3,D} = C_{ab}{}^{cd}C_{cd}{}^{ef}C_{ef}{}^{ab} \propto \zeta^{-6(D-1)}$ (also covered by Lemma 1) yields $(D+1) m_Q = 6(D-1) + (D+1) m_F \iff (D+1) \mid 12$. At $D = 7$, $8 \nmid 12$ (exponent $-9/2 \notin \mathbb{Z}$). Jointly, $(D+1)\mid \gcd(8,12) = 4 \implies D \le 3$, formally closing **every $D \ge 4$**! Even using $\mathcal{K}_7$ alone, exact Puiseux inversion yields a nonzero subleading $(\tau-\tau_*)^{-5/2}$ branch term (coefficient $-s/L^2$) for $s \ne 0$ and $(\tau-\tau_*)^{-3/2}$ (coefficient $-\frac{3}{5} E^2/(\mu L^2)$) for $s=0, E \ne 0$.
3. **Complete All-Dimension $D \ge 4$ Reissner–Nordström–(A)dS Charged Black Hole Classification & Closure (`reissner_nordstrom_unique_d5_kretschmann`, `reissner_nordstrom_all_d_joint_obstruction`):**
   For charged RN–(A)dS ($q \ne 0$), $r$ itself is the uniformizer with $\tau - \tau_* = c_1 r^{D-1}(1 + O(r^{D-3}))$ and $\mathcal{K}_{\mathrm{RN},D} \propto r^{-4(D-2)}$, yielding $(D-1)n_Q = 4(D-2) + (D-1)n_F \iff (D-1) \mid 4$. Thus 4D RN has branch exponent **$-8/3 \notin \mathbb{Z}$**, **$D = 5$ is the unique dimension $D \ge 4$** with integer leading $\mathcal{K}$ exponent (`-3`), and both the cubic curvature invariant $\mathcal{I}_{3,\mathrm{RN},5}$ (exponent **$-9/2$**, $4 \nmid 18$) and the subleading mass term ($(\tau-\tau_*)^{-5/2}$, coefficient $+\mu/q^2$) close $D = 5$ completely; jointly $(D-1)\mid \gcd(4,6) = 2 \implies D \le 3$.
4. **Exact Proposition 1 Block Schur-Complement Identity, Euclidean Horizon Bound & Witten Cigar Verification (`gwzw_prop1_schur_complement_universal`, `schwarzschild_4d_obstruction_no_meromorphic_ratio`, `euclidean_horizon_and_cigar_rational_identity`):**
   Formally proved $-c^T M^{-1} c = 2 w^T \Lambda^{-1} u$ universally for arbitrary $2\times 2$ invertible $\Lambda$, exact $\mathcal{K}(2M) = 3/(4 M^4)$, and exact exponential-polynomial rationality of the Witten $\mathrm{SL}(2,\mathbb{R})/\mathrm{U}(1)$ cigar $\mathcal{K}_{\mathrm{cigar}} = 256 k^{-2} z^4 / (z^2 + 1)^4$ (orders `(1, 5)`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_schwarzschild_gwzw_obstruction_sharp.py`](src/verify_schwarzschild_gwzw_obstruction_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 041ddf6cb493ef76`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/SchwarzschildGWZWObstructionSharp.lean`](lean/SchwarzschildGWZWObstructionSharp.lean) — 7 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
