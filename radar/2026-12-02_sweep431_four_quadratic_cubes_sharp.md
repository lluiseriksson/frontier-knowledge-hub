# Sweep #431 — `arXiv:2612.00899` (Four Quadratic Forms Whose Cubes Sum to Zero)

- **Contrib:** #414 | **OPP:** `OPP-2026-12-02-460` | **LEM:** `LEM-2026-12-02-14729`
- **Author:** Tathagata Basak (`math.NT`)
- **Contribution:** `contributions/2026-12-02_four_quadratic_cubes_sharp/`
- **Headline Improvements:**
  - **Master 1-line identity:** $q_B(x,y)^3+q_{-A}(x,y)^3+q_{-B}(y,x)^3+q_A(y,x)^3 = -2u^3 z_3\,\Delta_u(z)(x^2-y^2)^3$ ($f_5(B)=f_5(A)$ identically!), tripling Theorem 1 from $u\equiv 2,4\pmod 6$ to **all 6 mod-6 classes** with explicit primitive witnesses for $u=3,5,6,7$ and universal denominator-free parametrization.
  - **Lemma 3 counterexample & exact repair:** infinite family $\alpha=(2,b,1), \beta=(-1,-b,-2)$ satisfies all literal hypotheses and eq. (2) with $k=0$ at $b=0$ ($\neq\pm 9$, $0/0$ bug); exact identity $3D=(a_2-A_2)^3-(a_1-A_1)^3$ characterizes $D=0 \iff (a_2,A_2)\in\{(a_1,A_1),(-A_1,-a_1)\}$.
  - **Absolute $M_2(\mathbb{Z})$ invariant:** $R(u)=(4u^6-1)/(u^2(u^6-4))$ strictly decreasing for all $u\ge 2$, separating all distinct $u$ under arbitrary $M_2(\mathbb{Z})$ integral substitutions.
  - **Verification:** `verify_four_quadratic_cubes_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `7e958e09ef9cf6393525202e5048f60d6600cff5c287e30419c018a68701aab4`) + `FourQuadraticCubesSharp.lean` (`20/20` Lean 4.36.0 theorems, `7.78s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4` axiom-free + `1` `[propext]`-only).
