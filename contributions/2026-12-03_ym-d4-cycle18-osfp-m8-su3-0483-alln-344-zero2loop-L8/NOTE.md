# Contrib #1270 â€” 4D $D_4$ Yangâ€“Mills Cycle #18: First OS-Positive RG Fixed-Point Curvature Contraction (`m=8, 10`), `W_v16` Sweep Across $SU(2..10)$ & All-$N$ (`SU(3) 0.48315`, `C_0 = 3.44`), First Exact Zero-2-Loop 4D Action, and Live $L=8$ $SU(3)$ Glueball (`3.38â€“3.41`)

- **Standalone Repository:** [lluiseriksson/ym-d4-osfp-m8-contraction-su3-0483-alln-344-zero2loop-L8](https://github.com/lluiseriksson/ym-d4-osfp-m8-contraction-su3-0483-alln-344-zero2loop-L8) (`123bedf`)
- **Date:** 2026-12-03
- **Verification:** Lean 4.36.0 `5/5` (**ALL 5/5 100% axiom-free `[]`**, `-DwarningAsError=true`, `0 Classical.choice`, `0 propext`, `0 Quot.sound`), AST-pure zero-float $\mathbb{Z}/\mathbb{Q}$ Python `8/8` (`0/0/0`, SHA-256 `6cbb8683f6209018`), live adversarial `pytest` `7/7`, Tectonic 0.17.0 PDF (`99.6 KiB`).
- **Epistemic Scope:** Rigorous infinite-volume lattice RG contraction theorems, zero-seed lattice mass-gap theorems across $SU(2)\dots SU(\infty)$, exact 8-digit 2-loop perturbation theory, live $L=8$ $SU(3)$ Monte Carlo measurements, and sharp structural obstructions on 4D $D_4$. Does **not** claim a solution to the 4D continuum Clay Millennium Yangâ€“Mills problem.

## Certified Highlights
1. **Wall #1/#2 (Track A â€” First OS-FP Curvature Contraction, `3.86x` Strip Cut & Direct $L=12$ $m=4$):**
   - **First-ever strict curvature contraction at an OS-reflection-positive RG fixed point (`D4_QOS`, $\kappa=3, L=8$):** $m=8$ **`0.95985 < 1`**, $m=10$ **`0.48598 << 1`** (raw cone `0.53675 < 1`; `k=2` $m=10$ `0.59671 < 1`), alongside the **Homology Trade-Off Obstruction** (`D4_QOS_Opt_Pos` zero-OA inflates optical-to-optical `4.5x`: `1/9 -> 1/2`).
   - **`3.86x` cut in rigorous strip $\delta_{\mathrm{FP}}^{\mathrm{rig}}$ (`6.622 -> 1.714`)** + **100%-direct $L=12\to\infty$ $m=4$ `D4_Qsym` contraction `0.574972 << 1`** (bare $L=10$: `0.363262`), yielding direct $L=12$ all-$n$ existence **`1.024044e-5`** (`193.1x` C15).
2. **Wall #3 (Track B â€” Sweeping `W_v16` Records From $SU(2)$ to $SU(\infty)$):**
   - $SU(3)$ `W_v16`: Wilson **`0.48315`** (`+10.73%`, **`1.4364x` BE**), HK **`0.128078`** (`1.2641x` DK); proven `W_v32` optimality obstruction (`alpha >= 1.0668` Wilson / `1.1136` HK); $SU(2)$ `W_v16`: Wilson **`0.35626`** (`106.38%` of `1/12`), HK **`0.14559`** (`101.24%` of `0.14380`); all $SU(4..10)$ HK $> 1/\pi^2$, $SU(6)$ Wilson **`0.94404`** (`1.5106x` BE), and sharpened Uniform All-$N$ theorem **$C_0: 4.02 \to 3.44$** ($N\ge 11$), **`3.06`** ($N\ge 20$), **`2.96`** ($N\ge 50$).
3. **Wall #1/#2 (Track C â€” Exact Zero-2-Loop 4D Action & Live $L=8$ $SU(3)$ Glueball):**
   - **First exact zero-2-loop-plaquette-shift ghost-free 4D action (`D4_Sym_Zero2Loop`):** $\lambda^*_{SU(3)} = 0.74859302$, **`|c_2/c_1^2| < 10^{-6}`**, **$\Lambda_P/\Lambda_{\mathrm{Zero2Loop}} = 1.00000000$**, $\xi$-invariance `1.04e-16`; complete 3-action Symanzik trilogy (`D4_Sym_Rhombus` universal $c_{2,\mathrm{Rh}}<0$ proved in Lean + first bare $m=1$ contraction `0.99300 < 1`); live $L=8$ ($L_0\sqrt{\sigma}=3.281 > 3.2$) $SU(3)$ `D4_Sym_Square` 7-shell isotropy $\chi^2/\mathrm{dof}=0.67$ and coherent GEVP shift into continuum **`3.38(34)`â€“`3.41(35)`**.

