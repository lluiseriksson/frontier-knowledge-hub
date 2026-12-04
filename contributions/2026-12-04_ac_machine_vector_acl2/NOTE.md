# Cycle #393 — arXiv:2612.05752: Mechanized Verification of Complex-to-Vector Derivations in a Three-Phase AC Machine Model

- **Author:** Pablo Oscar Cayuela (UTN Facultad Regional Córdoba)
- **Target:** `arXiv:2612.05752` (`cs.LO`) — *Mechanized Verification of Complex-to-Vector Derivations in a Three-Phase AC Machine Model*
- **Contribution Directory:** `contributions/2026-12-04_ac_machine_vector_acl2/`
- **Verifier:** `verify_ac_machine_vector_acl2.py` (pure Python stdlib + `fractions.Fraction`, **zero floats**, exact `Q(\sqrt{3})` quadratic field arithmetic, symbolic multi-variable trigonometric quotient ring `Q[c_x, s_x, c_p, s_p]`, independent verification of ACL2 books `00–09`, non-vacuous torque sign-flip proof `+e^{j\varepsilon}` vs `-e^{j\varepsilon}`, and quadrature/inductance integrand check)
- **Formalization:** `AcMachineVectorAcl2.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Planar Complex-Vector Correspondence & Balanced Space-Vector Norm (`eq. 6–9`, `eq. 16–28`):**
   - Verified over symbolic polynomial indeterminates `(a, b, c, d)` that `Re(A B* + A* B) = 2 (A . B)`, `Im(A B* - A* B) = 2 (A x B)`, and `Im(A B*) = A x B = bc - ad`.
   - Verified in exact `Q(\sqrt{3})` (`s3^2 = 3`) that for `i_0 + i_1 + i_2 = 0`, `i_k = (3/2) i_0 + j (s3/2)(i_1 - i_2)` and `|i_k|^2 = (9/4)(i_0^2 + (1/3)(i_1 - i_2)^2)`.
2. **Three-Phase Collapse Lemma (`eq. 33–35`) & Generic `omega^2 + omega + 1 = 0` (`Sec. 4.2, 4.4`):**
   - Verified `(2/3) sum_{n=0}^2 (A . e_n) e_n = A` both concretely over `Q(\sqrt{3})` and generically over any non-real root `omega = u + j v` of `omega^2 + omega + 1 = 0` (`u = -1/2`, `4 v^2 = 3`), together with the strict positive lower bound `(x + 1/2)^2 + 3/4 >= 3/4 > 0` eliminating the degenerate real branch.
3. **Mutual Phase-Shift & Torque Sign Correction (`+e^{j\varepsilon}` vs Published `-e^{j\varepsilon}`, `Sec. 4.2, 4.3`):**
   - Verified symbolically without Pythagorean assumptions that `(p, q) . e^{j(x - phi)} = ((p, q) e^{j phi}) . e^{j x}`.
   - Verified `W = i_s conj(i_r e^{j eps})` has `Im(W) = i_s x (i_r e^{+j eps})` (confirming the sign fix over the published `-j eps` typo) and proved non-vacuity on `(i_s = 1 + j, i_r = 1, eps = 2pi/3)`, separating `+j eps` (`-1/2 - s3/2`) from `-j eps` (`-1/2 + s3/2`) by `-s3 != 0`.
4. **Inductance Winding Product-to-Sum Identity (`Sec. 5.1`):**
   - Verified `cos(a) cos(b) = (1/2)(cos(a-b) + cos(a+b))` in exact symbolic trig arithmetic and confirmed `2pi`-periodicity cancellation of the oscillating term in `F(2pi) - F(0) = pi cos((m - n) gamma)` across all `36` phase index pairs `(m, n) in {0..5}^2`.
- **Certificate SHA-256:** `16f561d998a0af3449b6aa86f9209d6938cdaf17ee43532e6fca827418347706` (`OVERALL: ALL PASS`, `PY_EXIT=0`, `LEAN_EXIT=0`, `20/20`, `0 Classical.choice`).
