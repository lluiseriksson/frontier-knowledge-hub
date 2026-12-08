# Research Pack: arXiv:2612.10957 (`YukawaHartreeBindingThreshold`)

- **Paper:** `arXiv:2612.10957` (`math.AP`)
- **Title:** The Yukawa--Hartree problem at fixed mass: sharp binding threshold, uniqueness of ground states, and comparison principle
- **Authors:** Zongyan Lv, Yimin Zhang
- **Sweep / Cycle:** `SW=19939` / `Cycle #1932` / `OPP-2026-12-08-19969`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural inequalities and operator-factorization identities of the fixed-mass Yukawa--Hartree problem: the sharp Gagliardo--Nirenberg--Yukawa energy bound $D_\mu(u) \le \frac{2}{N_c} \|u\|_2^2 \|\nabla u\|_2^2$, non-binding ground energy $e_\mu(N) = 0$ for $0 < N \le N_c$ versus strict binding threshold $N > N_c$, critical Lagrange multiplier linear floor $\omega(N) \ge \mu^2 \frac{N}{N_c}$ forcing $\omega(N) > \mu^2$ strictly above $N_c$, the comparison sign law $\mathrm{sign}(V - c Q) = \mathrm{sign}(\omega - \mu^2)$, and the symmetric operator factorization $L_+ = (A + cQ) A^{-1} (A - 2cQ)$ at $\omega = \mu^2$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_yukawa_hartree_binding_threshold.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/YukawaHartreeBindingThreshold.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
