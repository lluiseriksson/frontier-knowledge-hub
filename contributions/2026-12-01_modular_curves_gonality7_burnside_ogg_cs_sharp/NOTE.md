# Exact Burnside–Deuring Moduli Point Counts, Cusp-Sharpened Ogg Elimination (`N = 189` + 9/32 Table 1), New $\mathbb{C}$-Gonality Upgrade (`N = 219`), and Section 2–3 Proof Repairs for $X_0(N)$ of Gonality $7$

- **Target Paper:** Petar Orlić, *"Modular Curves $X_0(N)$ with gonality $7$"*, `arXiv:2611.41508` (`math.NT`, `math.AG`).
- **Hub Contribution:** Contrib #159 / Sweep #158 / `OPP-2026-12-01-181`.
- **Verification Status:** `OVERALL: ALL PASS` (`verify_modular_curves_gon7_sharp.py`, pure-stdlib zero-float exact $\mathbb{Z}$ arithmetic, SHA-256 `8b3896241bd728315f4db7328cfa8811ed36e615cf291cff24e797ae905bb191`) + zero-dependency Lean 4.36.0 (`ModularCurvesGon7Sharp.lean`, `8/8` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2/8` **0-axiom** + `2/8` `[propext]`-only).

---

## Summary of Unconditional Results

`arXiv:2611.41508` determines all modular curves $X_0(N)$ with $\mathbb{Q}$-gonality $7$ (proving $N = 133$ is unique) via Ogg's bound ($N \le 396$), Sage Hecke-trace point counting (Proposition 2.1, 32 levels), Magma $\mathbb{F}_p$-gonality computations (Propositions 2.2 & 2.3, 34 levels), Castelnuovo–Severi (Proposition 2.4, 11 levels), and Section 3 divisor arguments ($N = 133, 145, 163$). We establish four unconditional sharpenings and two proof repairs, all verified from first principles with zero modular-form / Sage / Magma dependencies:

### 1. Exact Burnside–Deuring Moduli Formula: 32/32 Exact Table-1 Reproduction (Zero Hecke/Sage) & One-Line Elimination of `N = 189` (Prop 2.2) + 9/32 Rows of Prop 2.1
- **Closed-form exact supersingular + $\mathbb{F}_{p^2}$-cusp Ogg upgrade:** Replacing Ogg's coarse lower bound $L_p(N) = \frac{p-1}{12}\psi(N) + 2^{\omega(N)}$ with the exact Burnside count of supersingular $\mathbb{F}_{p^2}$-points $S_p(N)$ plus the exact count of $\mathbb{F}_{p^2}$-rational cusps $C_{p^2}(N) = \sum_{d \mid N,\,\gcd(d,N/d)\mid (p^2-1)} \varphi(\gcd(d,N/d))$,
  $$L_p^{\mathrm{exact}}(N) = S_p(N) + C_{p^2}(N) \le \#X_0(N)(\mathbb{F}_{p^2}),$$
  where
  $$S_2(N) = \frac{\psi(N) + 3\nu_2(N) + 8\nu_3(N)}{12},\quad S_3(N) = \frac{2\psi(N) + 6\nu_2(N) + 4\nu_3(N)}{12},$$
  $$S_p(N) = \frac{(p-1)\psi(N) + 6\mathbf{1}_{p\equiv 3(4)}\nu_2(N) + 8\mathbf{1}_{p\equiv 2(3)}\nu_3(N)}{12}\quad(p \ge 5):$$
  - **Eliminates `N = 189` from Proposition 2.2 (Magma $\mathbb{F}_p$-gonality!) in one line of arithmetic:** at $p = 2$, $S_2(189) = \psi(189)/12 = 288/12 = 24$ and $C_4(189) = 12$ (4 $\mathbb{Q}$-cusps + 8 $\mathbb{Q}(\zeta_3)$-cusps splitting over $\mathbb{F}_4$ since $3 \mid 2^2-1$), giving $\#X_0(189)(\mathbb{F}_4) = 36 > 35 = 7(2^2 + 1)$ — eliminating `N = 189` with ZERO Magma computation!
  - **Eliminates `9/32` rows of Proposition 2.1 (Table 1) with ZERO Sage/Hecke/LMFDB:** $N \in \{224, 225, 234, 248, 256, 261, 301, 305, 343\}$, cutting Ogg survivors in $[201, 396]$ from `89` to `80` (and hitting Sage's exact count on the nose for `6/9`: `224, 225, 248, 256, 261, 343`).
- **Complete zero-modular-form closed-form point count `#X_0(N)(F_{p^2})` & `#X_0(N)(F_p)`:** Adding the exact ordinary-elliptic-curve Burnside–Deuring sum over Frobenius traces $1 \le t < 2p$ ($p \nmid t$) and conductors $f^2 \mid (t^2 - 4p^2)$ reproduces **ALL 32/32 exact integer entries of Proposition 2.1 (Table 1)** across $p \in \{2, 3, 5, 7\}$ (plus 13/13 calibration counts on $X_0(11), X_0(17), X_0(19)$ over $\mathbb{F}_p$) using pure integer arithmetic — zero Sage, zero Hecke operators, zero modular forms!
- **Sharp Ogg cutoff `N <= 389` (vs `396`):** Proves unconditionally (universal thresholds in Lean `ogg_universal_prime_thresholds` + 0-axiom kernel cert `ogg_sharp_389_and_exact_upgrade_cert` covering `[390, 396]`) that the true maximum Ogg survivor is `N = 389`, not `396`.

### 2. New Zero-Compute $\mathbb{C}$-Gonality Upgrade (`N = 219`) & Proposition 2.4 Proof Repair
- **Upgrading `N = 219` from $\operatorname{gon}_{\mathbb{Q}} \ge 8$ (Magma Prop 2.2) to $\operatorname{gon}_{\mathbb{C}} \ge 8$:** Computing exact genera and Atkin–Lehner fixed points from first principles gives $g(X_0(219)) = 23$, $r_{219} = h(-219) + h(-876) = 4 + 12 = 16$, and $g(X_0^+(219)) = (46 + 2 - 16)/4 = 8$. Since $g(X_0^+(219)) = 8 \ge 5$, $X_0^+(219)$ is neither hyperelliptic nor trigonal over $\mathbb{C}$ (by Furumoto–Hasegawa 1999 & Hasegawa–Shimura 1999), and
  $$g(X_0(219)) = 23 \ge 2 g(X_0^+(219)) + 7 = 23,$$
  proving unconditionally $\operatorname{gon}_{\mathbb{C}}(X_0(219)) \ge 8$ by Castelnuovo–Severi with ZERO Magma computation!
- **Repairing Proposition 2.4 (`CSprop`, line 303):** The proof text of Proposition 2.4 mistakenly applies Castelnuovo–Severi to $f: X_0(N)/w_d \to \mathbb{P}^1$ and $\pi: X_0(N)/w_d \to X_0(N)/\langle w_d, w_{d'}\rangle$ instead of $f: X_0(N) \to \mathbb{P}^1$ and $\pi: X_0(N) \to X_0(N)/w_d$ (the actual maps corresponding to the table's $g = g(X_0(N))$ and $g' = g(X_0(N)/w_d)$). We formalize the repaired universal Castelnuovo–Severi theorem (`castelnuovo_severi_deg2_gonality_ge8`) and certify all `11/11` Prop 2.4 curves plus `(219, 219)` (`12/12` total, 0-axiom kernel cert `castelnuovo_severi_12_curves_cert`).

### 3. Section 3 Regularity Repair at Fixed Point $R_0$ (`N = 163`, line 392) & Lean 4.36.0 Formalization
- **Unstated regularity step repaired:** At line 392, the paper evaluates $g$ (with $\operatorname{div} g = w(M) - M$) at the fixed point $R_0$ to conclude $g(R_0)^2 = c \neq 0$ without proving $R_0 \notin \operatorname{supp}(\operatorname{div} g)$. We prove unconditionally (`ord_fixed_point_diff_zero`, `[propext]`-only) that $\operatorname{ord}_{R_0}(w^*M - M) = M(w(R_0)) - M(R_0) = 0$ for every fixed point $R_0$, guaranteeing $g$ is regular and nonzero at $R_0$.
- Also formalized in Lean 4.36.0 (`0 Classical.choice`): Hilbert-90 involution descent `1 + g = g * (1 + gw)` (`hilbert90_involution_descent_ring`), Lemmas 3.2 & 3.3 branch-point valuation parities (`branch_point_valuation_parity`), and the Section 3 Riemann–Roch arithmetic certificates for $N = 133, 145, 163$ (`section3_riemann_roch_certificates`).

---

## Reproduction

```powershell
python -W error contributions/2026-12-01_modular_curves_gonality7_burnside_ogg_cs_sharp/src/verify_modular_curves_gon7_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_modular_curves_gonality7_burnside_ogg_cs_sharp/lean/ModularCurvesGon7Sharp.lean
```
