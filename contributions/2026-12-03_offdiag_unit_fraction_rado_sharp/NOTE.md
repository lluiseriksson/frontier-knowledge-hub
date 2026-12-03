# Sharp Universal $2k\ell$ Ramsey Bound, Theorem 3.3 Proof-Threshold Bug & Cubic Repair, and Exact Off-Diagonal Rado Certifications (`arXiv:2612.02949`)

- **Target paper:** Collier Gaiser & Mykyta Zavhorodko, *"Off-diagonal Rado numbers for equations with unit fractions"*, `arXiv:2612.02949` (2026).
- **Exact Python verifier (zero floats):** [`verify_offdiag_unit_fraction_rado_sharp.py`](src/verify_offdiag_unit_fraction_rado_sharp.py) — `OVERALL: ALL PASS` (`14.172s`) under `python -W error`, SHA-256 `2e760d2c69cd1c42c1a9ef75892413562a7d10a183099ad09b0db9029a12a04d` (see [`offdiag_unit_fraction_rado_sharp_cert.json`](certificates/offdiag_unit_fraction_rado_sharp_cert.json)).
- **Lean 4.36.0 formalization (zero `Classical.choice`):** [`OffDiagUnitFractionRadoSharp.lean`](lean/OffDiagUnitFractionRadoSharp.lean) — 20/20 machine-checked theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary of Four Sharp Contributions & Complete Verification

Gaiser & Zavhorodko study the off-diagonal Rado numbers $f(\mathcal{U}_k, \mathcal{U}_\ell)$ and $f(\mathcal{L}_k, \mathcal{U}_\ell)$ for linear sums $\mathcal{L}_k: \sum_{i=1}^k x_i = x_{k+1}$ and unit-fraction sums $\mathcal{U}_\ell: \sum_{i=1}^\ell 1/x_i = 1/x_{\ell+1}$, proving $f(\mathcal{U}_k, \mathcal{U}_\ell) = f(\mathcal{L}_k, \mathcal{U}_\ell) = k\ell^2$ for large $k$ (Theorems 3.2–3.3), $f(\mathcal{L}_k, \mathcal{U}_\ell) \le 3k\ell$ for $k \ge 4$ and $\ell \ge k^2$ (Theorem 4.4), and posing Open Problem 5.1 ($f(\mathcal{L}_k, \mathcal{U}_\ell) \le (k+1)\ell$?).

We deliver a **sharp 33% universal improvement of Theorem 4.4**, catch and repair a **genuine proof-threshold bug in Theorem 3.3**, verify all identities in the paper, independently certify 16 table entries, and compute a **new beyond-paper exact Rado number**:

### 1. Sharp Universal Upper Bound $f(\mathcal{L}_k, \mathcal{U}_\ell) \le 2k\ell$ (33% Improvement Over Theorem 4.4, Machine-Proved in Lean 4!)
- **Symmetric Reciprocal Bracket Lemma:** If $\Delta(w) = B$ and both $w(\ell - d)$ and $w(\ell + d)$ are Blue with $1 \le d < \ell$ and $\ell \equiv d \pmod 2$, then
  $$\underbrace{\frac{1}{w(\ell - d)} + \dots + \frac{1}{w(\ell - d)}}_{\frac{\ell - d}{2}\text{ times}} + \underbrace{\frac{1}{w(\ell + d)} + \dots + \frac{1}{w(\ell + d)}}_{\frac{\ell + d}{2}\text{ times}} = \frac{1}{2w} + \frac{1}{2w} = \frac{1}{w}$$
  gives an immediate Blue $\mathcal{U}_\ell$ solution!
- **Universal Sharp Theorem ($f(\mathcal{L}_k, \mathcal{U}_\ell) \le 2k\ell$ for ALL $k \ge 4$ and ALL $\ell \ge \max(4k, k^2 - k + 2)$):**
  1. *Case 1 ($\Delta(1) = B$):* Already fits inside $[1, 2k\ell]$ (and inside $[1, (k+1)\ell]$ whenever $\ell$ is even, $\Delta(k+1) = R$, or $k$ is odd).
  2. *Case 2 ($\Delta(1) = \Delta(2) = R$):* **Fits ENTIRELY inside $[1, (k+1)\ell]$** (resolving Open Problem 5.1's bound for Case 2!) for ALL $k \ge 4, \ell \ge 2k$:
     - $\ell$ odd $\implies$ Bracket Lemma at $w = k, d = 1$;
     - $\ell$ even, $\Delta(3) = R \implies (k-3)\cdot 2 + 3 + 3 = 2k$, Bracket Lemma at $w = k, d = 2$;
     - $\ell$ even, $\Delta(3) = B \implies m = \lfloor(k+4)/6\rfloor$ satisfies $k - 1 \le 6m \le 2k - 2$ for ALL $k \ge 4$, so $6m$ is a sum of $k - 1$ Red numbers from $\{1, 2\}$, and Bracket Lemma at $w = 3, d = 2m$ kills it!
  3. *Case 3 ($\Delta(1) = R, \Delta(2) = B$):* **Collapses BOTH Case 3 and Case 4 of Theorem 4.4 into one 6-line proof without branching on $\Delta(3)$!** Since $2k\ell \le N$, $\Delta(2) = B \implies \Delta(2\ell) = R \implies \Delta(2k\ell) = B \implies \Delta(2k) = R$. For $a \in \{0, 1, 2, 3\}$ (valid for all $k \ge 4$), $S_a = a(2k) + (k - 1 - a)\cdot 1 = (k - 1) + a(2k - 1)$ runs over a **complete residue system modulo $4$** because $2k - 1$ is odd. Choosing $S_a \equiv 0 \pmod 4$ ($\ell$ even) or $S_a \equiv 2 \pmod 4$ ($\ell$ odd) gives $S_a = 2d$ with $d \equiv \ell \pmod 2$ and $2(\ell + d) \le 2k\ell$, yielding a contradiction via the Bracket Lemma at $w = 2$!
- **Full Ramsey Proof in Lean 4:** Formalized end-to-end on an arbitrary 2-coloring $\Delta : \mathbb{N} \to \mathrm{Bool}$ (`sharp_2kl_master_ramsey_theorem_universal`, `0 Classical.choice`)!

### 2. Proof-Threshold Bug Audit & Exact Cubic Repair of Theorem 3.3 (`Theorem:L_kU_l`)
- **Genuine Proof Bug Exposed:** In Theorem 3.3, the authors define $K' = \max\{K(\ell), 2(\ell^2 - \ell)\}$ for $\ell \ge 3$ and claim the proof holds for all $k \ge K'$. We exhibit **three distinct negative-multiplicity failures**:
  - *Case 1 (eq. on line 369):* requires $k - (2\ell^2 - \ell) \ge 0$, which is **strictly negative** ($-\ell < 0$) at $k = 2(\ell^2 - \ell)$ for every $\ell \ge 3$ (specifically $\ell=3, k\in[12,14]$; $\ell=4, k\in[24,27]$; $\ell=5, k\in[40,44]$; $\ell=6, k\in[60,65]$)!
  - *Case 3 ($\alpha_1, \beta_1$, line 409):* $k - \alpha_1 - \beta_1 < 0$ persists up to **$k = 39$ at $\ell = 4$** (`39 - 32 - 10 = -3`) and **$k = 89$ at $\ell = 5$** (`-4`).
  - *Case 3 ($\alpha_2, \beta_2$, line 413):* $k - \alpha_2 - \beta_2 < 0$ persists up to **$k = 29$ at $\ell = 3$** (`29 - 21 - 10 = -2`, vs paper's $K' = 12$!), **$k = 71$ at $\ell = 4$** (`-3`, vs $K' = 24$!), and **$k = 139$ at $\ell = 5$** (`-4`, vs $K' = 40$!)!
- **Exact Cubic Repair:** Proved universally in Lean 4 that the corrected cubic threshold
  $$K'_{\mathrm{corr}}(\ell) = \max\bigl\{K(\ell),\ (\ell + 1)(\ell^2 + \ell - 2)\bigr\} \qquad (\ell \ge 3)$$
  makes **all four** multiplicity coefficients unconditionally nonnegative for every $\ell \ge 3$ and $k \ge K'_{\mathrm{corr}}(\ell)$.
- Certified exact Lemma 3.1 gap constants $\alpha(\ell)$ for $\ell = 2..6$: $\alpha(2) = 1$, $\alpha(3) = \tfrac{1}{2}$, $\alpha(4) = \tfrac{1}{6}$, $\alpha(5) = \tfrac{1}{12}$, $\alpha(6) = \tfrac{1}{60}$.

### 3. Complete Algebraic Audit of Lemma 2.4, Theorem 3.2, Theorem 4.1 & Lemma 2.3
- Machine-checked all linear and unit-fraction identities of Lemma 2.4 (`k(k+10)\ell`), all 7 unit-fraction equations of Theorem 3.2 (`f(\mathcal{U}_k,\mathcal{U}_\ell) = k\ell^2`), Theorem 4.1's avoiding coloring validity and prime lower bound (`k\ell + k`), Remark 4.2 (`2\ell + 3`), and Lemma 2.3's LCM-duality algebra.

### 4. Exact Certification of 16 Table Values + New Beyond-Paper Value $f(\mathcal{L}_2, \mathcal{U}_{11}) = 25$
- Independently certified **16 exact values** from Tables 1–5 (`f(L_2..L_5, U_2) = 10, 12, 16, 20`; `f(L_2, U_3..U_9) = 15, 12, 20, 16, 20, 21, 21`; `f(L_3, U_6..U_7) = 20, 24`; `f(U_3..U_5, U_2) = 24, 16, 24`) with explicit avoiding colorings on $[1, f - 1]$ and exhaustive unsatisfiability on $[1, f]$ (including exhaustive Lean 4 kernel proofs of $f(\mathcal{L}_2, \mathcal{U}_2) = 10$, $f(\mathcal{L}_3, \mathcal{U}_2) = 12$, and $f(\mathcal{L}_2, \mathcal{U}_4) = 12$).
- **New Beyond-Paper Exact Rado Number:** Computed and certified
  $$f(\mathcal{L}_2, \mathcal{U}_{11}) = \mathbf{25} = 2\cdot 11 + 3$$
  (avoiding coloring on $[1, 24]$ + exhaustive unsatisfiability on $[1, 25]$ in `11,566` exact nodes), sharply attaining Remark 4.2's prime lower bound ($2\cdot 11 + 1 = 23$ prime) and supporting Open Problem 5.1 ($25 \le 33 = 3\cdot 11$).

---

## Verification & Artifacts
- `python -W error contributions/2026-12-03_offdiag_unit_fraction_rado_sharp/src/verify_offdiag_unit_fraction_rado_sharp.py` -> `OVERALL: ALL PASS` (`14.172s`), SHA-256 `2e760d2c69cd1c42c1a9ef75892413562a7d10a183099ad09b0db9029a12a04d`.
- `lean -DwarningAsError=true contributions/2026-12-03_offdiag_unit_fraction_rado_sharp/lean/OffDiagUnitFractionRadoSharp.lean` -> `LEAN_EXIT=0`, **20/20 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
