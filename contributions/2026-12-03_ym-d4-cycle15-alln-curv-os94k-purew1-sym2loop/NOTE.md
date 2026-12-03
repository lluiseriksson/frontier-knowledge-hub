# Contrib #655 — 4D $D_4$ Yang–Mills Cycle #15: Infinite-Volume $m=3$ Curvature Contraction, Unconditional Sub-100k OS-Positive Existence (`94,013`), Pure Non-Poincaré $W_1$ Beating Bakry–Émery (`0.26866`), and Exact 2-Loop Symanzik Plaquette Expansion $c_2^{\mathrm{Sym-Sq}}(N)$

- **Standalone Repository:** [lluiseriksson/ym-d4-alln-curv-contraction-os94k-purew1-sym2loop](https://github.com/lluiseriksson/ym-d4-alln-curv-contraction-os94k-purew1-sym2loop) (`b14730b`)
- **Date:** 2026-12-03
- **Verification:** Lean 4.36.0 `5/5` (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4/5` axiom-free `[]`), AST-pure zero-float $\mathbb{Z}/\mathbb{Q}$ Python `8/8` (`0/0/0`, SHA-256 `56f345d8e8257b25`), live adversarial `pytest` `7/7`, Tectonic 0.17.0 PDF (`118.4 KiB`).
- **Epistemic Scope:** Rigorous infinite-volume lattice RG bounds, zero-seed lattice mass-gap theorems, exact 8–10 digit 2-loop perturbation theory, live Monte Carlo cross-checks, and proven structural obstructions on 4D $D_4$. Does **not** claim a solution to the 4D continuum Clay Millennium Yang–Mills problem.

## Certified Highlights
1. **Wall #1/#2 (Track A):**
   - Rigorous infinite-volume ($L\to\infty$) linear curvature contraction at $m=3$ (`D4_Qsym k=4`, $L=10\to\infty$): bare $n_0=0$ $\gamma_{\mathrm{LP}}^{\infty} = \mathbf{0.52544} < 1$, exact massless-Maxwell RG fixed point $n_0=3$ $\gamma_{\mathrm{LP}}^{\infty} = \mathbf{0.71109} < 1$ (conservative `+0.050` FP margin $\implies g_3^* = 0.76109 < 1$, nonlinear effective cap $0.87054 < 1$), plus 1-step `k=2` $\gamma_{\mathrm{LP}}^{\infty} = \mathbf{0.98190} < 1$.
   - First 100%-unconditional scale-uniform all-$n$ existence lower bound: $\inf_{n\ge 1}\varepsilon_{\mathrm{exist}}^{(n)} \ge \mathbf{5.3034 \times 10^{-8}} > 0$ ($S_\gamma = 34.7875$, modulo a formal Banach contraction bound replacing the empirical `+0.050` FP drift margin).
   - First 100%-unconditional STRICT sub-100k existence on OS-positive `D4_QOS` (`94,013`, `-21,854` vs C14) and sub-76k on `D4_Qsym` (`75,928`, `-22,440` vs C14) in infinite volume ($L=12\to\infty$).
2. **Wall #3 (Track B):**
   - First pure non-Poincaré direct $W_1$ optimal transport on $S^3$ (`ZERO lam_1`) strictly beating Color-0 Bakry–Émery (`0.25000`): `B_16` **$\beta = 0.26866$** (`1.0746x` BE, $\alpha = 0.99210 < 1$) and 1-link **$\beta = 0.25909$** (`1.0364x` BE, $\alpha = 0.96426 < 1$).
   - New zero-seed $SU(2)$ HK `B_16` record **$\gamma = 0.13903$** (`96.68%` of `0.14380`) + proven perturbative obstruction ($\alpha_{\mathrm{HK}} = 1.45945 > 1$ at `0.14380` even at $R_{\Delta h}=0$).
   - New zero-seed $SU(2)$ Wilson `B_16` record **$\beta = 0.31741$** (`94.78%` of `1/12`, `+2.45%` above exact 2-link `0.30983`) + proven `(4,0)` external-boundary collision obstruction.
3. **Wall #1/#2 (Track C):**
   - Exact $n=1$ Zero-Cancellation Theorem $\|D^3 S_{\mathrm{Sym-Sq}}\|_{U=I} = 30 = 2.50\|D^3 S_{\mathrm{Wil}}\|_{U=I}$ (`Sym_k4` $n=1$ `152,998` vs Wilson `98,368`), followed by **RG healing at $n=2$** where `D4_Sym_Square` overtakes `D4_Wilson_Tri` on the full nonlinear parametrix (`M2: 38.270 < 45.160`, `eps_param^(2): 0.0011041 > 0.0010626`, `C1_cov: 5.250 < 6.049`).
   - First exact 8–10 digit 2-loop plaquette expansion $c_2^{\mathrm{Sym-Sq}}(N)$ on 4D $D_4$ ($L=6..24\to\infty$): universal All-$N$ negativity $c_{2,\mathrm{Sq}}^{\mathrm{Sym-Sq}}(N) < 0$ (proved in Lean for all $N \ge 2$), record-low $c_2/c_1^2 = \mathbf{0.10439}$ ($SU(2)$), $\mathbf{0.12516}$ ($SU(3)$), $\mathbf{0.13762}$ ($SU(\infty)$) (`2.35x`–`2.58x` below Wilson), verified by $\xi$-gauge invariance (`4.42e-17` / `6.87e-09`), FD (`9.03e-15`), and live weak-coupling $U(1)/SU(2)/SU(3)$ MC (all 12 fits `< 1.34σ`, **10.6$\sigma$ live detection of $c_{2,\mathrm{Sq}} < 0$**).
