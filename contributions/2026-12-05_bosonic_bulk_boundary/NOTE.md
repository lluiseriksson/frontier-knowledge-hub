# Many-Body Symmetry Protected Bulk-Boundary Correspondences for Bosonic Dynamical Matrices (`arXiv:2612.04660`)

- **Authors:** Alan Gardin, Emilio Cobanera, Giuseppe Carlo Tettamanzi
- **Cycle:** #436 (`2026-12-05`)
- **Domain:** `quant-ph` / `math-ph` (`7,680` cumulative Lean 4.36.0 theorems)
- **OV=0 Check:** Verified `2612.04660` absent from `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json` prior to formalization.

## Exact Mathematical & Physical Verification (`verify_bosonic_bulk_boundary.py`)

Executed cleanly under `python -W error` using exact $\mathbb{Q}[i]$ arithmetic (`fractions.Fraction`, zero floats anywhere):
`CERT_SHA256=be58a716dc3f261d4bedd2a19d7e08f2d94b11523100508f5a934b2c4b4f2294` (`OVERALL: ALL PASS`).

1. **General Bosonic Dynamical Matrix & QBH Lie Closure (`Prop apx:reduction`):**
   - Verified Krein/particle-hole constraints $\tau_1 G^* \tau_1 = -G$, $\tau_3 G^\dagger \tau_3 = G$, Hermitian partner $H = G \tau_3$ with $G G^\dagger = H^2$, shifted resolvent $(G - \omega) = (H - \omega \tau_3)\tau_3$ ($\omega = 7/5$), normality criterion $K \Delta + \Delta K^* = 0$, and QBH commutator Lie-algebra closure $G_3 = -i[G_1, G_2]$ on non-trivial $6 \times 6$ $\mathbb{Q}[i]$ models.
2. **All Seven Many-Body Symmetry Classes & `apx:other`:**
   - Verified the quadrature basis map $E G E = \begin{bmatrix} iN & V \\ M & -iN^T \end{bmatrix}$ (`N = A - S_1`, `V = S_3 + S_2`, `M = S_3 - S_2`) via $\tilde E = \tau_1 + \tau_3$ and decomposition $G = \beta_1 \otimes S_1 + \beta_2 \otimes S_2 + \beta_3 \otimes S_3 + i I_2 \otimes A$ with Lorentz generators $\beta_1 = -i\sigma_1$, $\beta_2 = -i\sigma_2$, $\beta_3 = \sigma_3$.
   - Verified all 7 classes (`{I_B}`, `{T}`, `{N}`, `{S}`, `{T, N}`, `{T, S_2}`, `{N, S}`), light-like shear $\mathcal{N}+\mathcal{S}_2$ upper-triangularity ($S_1=0, S_2=S_3 \implies M=0$, path-invariant $\det G = \det(iA)^2$), and $SU(2)$ doublet quaternion relations $e_\alpha^2 = -I$, $e_1 e_2 = e_3$.
3. **Bosonic Kitaev Chain Exact Majorana-Boson Modes (`Eqs. 2378–2410`):**
   - Verified exact rational zero-mode kernel vectors $N v_L = 0$ and $N^T v_R = 0$ on odd chains $N = 3, 5, 7, 9, 11$ across both $|t| > |\delta|$ and $|\delta| > |t|$ regimes, Hermitian quadrature constraints $\tau_1 w^* = w$, and exact symplectic pairing $[L, R] = i(M+1)(-\epsilon)^M$ (`1458/16807 * i` for $N=11$, $t=1, \delta=2/5$).
   - Verified non-zero even-chain determinants $\det N = ((t-\delta)(t+\delta)/4)^M$ (`194481/100000000` at $N=8$) and single-bond finite-size boundary residual $(t-\delta)/2 \cdot (-\epsilon)^{M-1} = 59049/403536070$ at $N=20$.
4. **Bosonic SSH & Barnett Chain (`Eqs. 2059–2200`):**
   - Verified hidden sublattice squeezing $[G_{\text{SSH}}, \beta_1 \otimes \nu_3 \otimes I_3] = 0$, local unitary mapping $K_{\text{st}} = i A$ ($A^T = -A$), and Pfaffian invariant sign flip $\operatorname{Pf} A(0)\operatorname{Pf} A(\pi) = -3/4 < 0$ vs $+3/4 > 0$.
   - Verified Barnett's chain ($J=1, \bar{\epsilon}=1/2, u=3/10$) hidden squeezing $[G_B, \beta_2'] = 0$, exact odd-chain boundary eigenmode $N_B v_{\text{bd}} = -u v_{\text{bd}}$ with spatial decay ratio $r = -1/3$, protecting gap $g = 7/10 < \sqrt{91}/10$ (band gap), and exact single-mode Jordan nilpotency $G^2 = 0$ at detuning $\Delta_B = 2J$.

## Constructive Zero-Axiom Lean 4.36.0 Proof (`BosonicBulkBoundary.lean`)

- `20` public `theorem`s verified under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`.
- Highlights: universal quantified proofs over `Int`/`Nat` for Lorentz signature `c^2 - a^2 - b^2`, quadrature blocks `E G E`, light-like shear cancellation `S3 - S2 = 0`, BKC Majorana-Boson recurrence `bkc_left_recurrence_universal` and closed-form symplectic sum `bkc_symp_commutator_universal`, Barnett's band-gap vs protecting-gap separation `g*g < g*(g + 2*u)`, and Bosonic SSH Pfaffian phase flip `(t1 + t2)*(t1 - t2) < 0`.
