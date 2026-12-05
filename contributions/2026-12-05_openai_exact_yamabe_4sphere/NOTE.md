# Cycle #423 — OpenAI Family 381 (Paper 5): The Exact Yamabe Invariant of an Exotic Four-Sphere (`openai/math` Commit `231fff3d`)

- **Paper:** *The exact Yamabe invariant of an exotic four-sphere* (OpenAI, Dec 4–5, 2026, `openai/math` Family 381 #5 of 6)
- **Domain / Scope:** `math.DG` / `math.GT` (`OV=0` untouched target)
- **Core Result (`Theorem thm:existence`):** Constructs a smooth homotopy $4$-sphere $E$ with exact smooth Yamabe invariant $Y(E) = -8\sqrt{2}\,\pi$ strictly unattained in every conformal class ($Y(E,[g]) < -8\sqrt{2}\,\pi$ for all metrics $g$), proving nonvanishing of the Airy monopole degree $\nu(E) \equiv \pm 1 \pmod 3$ on the turning-angle-$3\pi$ cone reduction alongside a complete Kähler–Einstein exhaustion lower bound.

## Verified Geometric & Gauge-Theoretic Checks
1. **Canonical Reference Calibration & $SO(r)$ Threshold (`E-calibration.tex`, `E-equations.tex`):**
   - Verified coroot norm $h = |H|^2 = 3$, $|v_*|^2 = 3$, $|\psi_*|^2 = 6$, $|F_{A_*}^+|^2 = 3/2$, exact zero orbit defect $h/2 + |M(v_*)|^2/2 - |v_*|^2 = 0$, Hermitian Weitzenböck algebraic cancellation, and the exact $SO(r)$ positivity boundary $1/r - 1/4 > 0 \iff 1 \le r \le 3$ (vanishing at $r = 4$).
2. **Turning-Angle-$3\pi$ Cone Lift Enumeration (`Eq. eq:cone-order`, `eq:cone-allowed`):**
   - Exhaustively enumerated all $6$ order-$3$ cone lifts $(x,y) \in \{1/6, 1/2\} \times \{0, \pm 1/3\}$, checked $\operatorname{dist}(\lambda,\mathbb{Z}) \ge 1/6 = \beta/2$ across all $8$ spinor weights $\lambda \in \{\pm x, \pm 3x, \pm x\pm y\}$ and noncentral connection threshold $\operatorname{dist}(2x,\mathbb{Z}) = 1/3 \ge \beta$, and proved $3 d_{\mathrm{eq}} \pm 1 \not\equiv 0 \pmod 3$.
3. **Crossed-Bar Windings:** Confirmed cuff/external winding sums equal $1$ at both seams $3$ and $5$ (`E-crossing.tex`).

## Verification Summary
- Python verifier (`python -W error`, pure-stdlib zero-float): `verify_openai_exact_yamabe_4sphere.py` -> `OVERALL: ALL PASS` (`CERT_SHA256` recorded in `cert_openai_exact_yamabe_4sphere.json`)
- Lean 4.36.0 (`-DwarningAsError=true`): `OpenAiExactYamabe4Sphere.lean` -> `20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`
