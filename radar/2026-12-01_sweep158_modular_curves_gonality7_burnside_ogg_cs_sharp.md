# Sweep #158 — Modular Curves $X_0(N)$ of Gonality 7: Burnside–Deuring Point Counts, Cusp-Ogg Upgrade (`N = 189` + 9/32 Table 1), New $\mathbb{C}$-Gonality (`N = 219`) & Proof Repairs (`arXiv:2611.41508`)

- **Date:** 2026-12-01
- **Target Paper:** Petar Orlić, *"Modular Curves $X_0(N)$ with gonality $7$"* (`arXiv:2611.41508`, `math.NT`, `math.AG`).
- **Contribution Folder:** `contributions/2026-12-01_modular_curves_gonality7_burnside_ogg_cs_sharp/`
- **Opportunity ID:** `OPP-2026-12-01-181`

## Key Results Verified
1. **Closed-Form Burnside–Deuring Moduli Point Counts & Ogg Upgrade:** Exact closed-form $L_p^{\mathrm{exact}}(N) = S_p(N) + C_{p^2}(N)$ eliminates **`N = 189` from Prop 2.2 (Magma)** in one line (`24 + 12 = 36 > 35` at $p=2$) and **`9/32` rows of Prop 2.1 (Table 1)** with ZERO Sage/Hecke (`[201,396]` survivors `89 -> 80`); adding ordinary traces reproduces **ALL 32/32 Table 1 counts** & 13/13 $\mathbb{F}_p$ calibrations to the exact integer with zero modular forms/Hecke; sharpens Ogg cutoff `N <= 396 -> 389`.
2. **New $\mathbb{C}$-Gonality Upgrade (`N = 219`) & Prop 2.4 Proof Repair:** Proved $g(X_0(219)) = 23$, $r_{219} = 16$, $g(X_0^+(219)) = 8$, giving $23 \ge 2\cdot 8 + 7 = 23$ and upgrading `N = 219` from Magma $\operatorname{gon}_{\mathbb{Q}} \ge 8$ (Prop 2.2) to zero-compute Castelnuovo–Severi $\operatorname{gon}_{\mathbb{C}}(X_0(219)) \ge 8$; repaired the Prop 2.4 proof copy-paste error ($X_0(N) \to X_0(N)/w_d$ vs $X_0(N)/w_d \to X_0(N)/\langle w_d, w_{d'}\rangle$).
3. **Section 3 Regularity Repair (`N = 163`, line 392) & Lean 4.36.0 Formalization:** Proved $\operatorname{ord}_{R_0}(w^*M - M) = 0$ repairing the unstated regularity step for $g(R_0)^2 = c \neq 0$, plus Hilbert-90 descent, branch-point parity (Lemmas 3.2 & 3.3), and Riemann–Roch certs ($N = 133, 145, 163$).

## Verification Artifacts
- Python verifier (`python -W error`, zero-float): `verify_modular_curves_gon7_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `8b3896241bd728315f4db7328cfa8811ed36e615cf291cff24e797ae905bb191`.
- Lean 4.36.0 (`-DwarningAsError=true`): `ModularCurvesGon7Sharp.lean` -> `EXIT 0`, `8/8` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
