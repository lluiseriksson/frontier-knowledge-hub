# Sweep #593 — Gaiser & Zavhorodko (`arXiv:2612.02949`): Off-Diagonal Unit-Fraction Rado Numbers Sharp

- **Contribution:** `#577` (`contributions/2026-12-03_offdiag_unit_fraction_rado_sharp/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-616` / `LEM-2026-12-03-14761`
- **Target Paper:** Collier Gaiser & Mykyta Zavhorodko, *Off-diagonal Rado numbers for equations with unit fractions* (`arXiv:2612.02949`)
- **Exact Verifier:** `verify_offdiag_unit_fraction_rado_sharp.py` (`OVERALL: ALL PASS`, `14.172s`, zero floats, SHA-256 `2e760d2c69cd1c42c1a9ef75892413562a7d10a183099ad09b0db9029a12a04d`)
- **Lean 4.36.0 Proof:** `OffDiagUnitFractionRadoSharp.lean` (20/20 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Sharp Advances
1. **Sharp Universal $2k\ell$ Ramsey Upper Bound (33% Sharpening of Theorem 4.4, Proved End-to-End in Lean 4):** Introduced the Symmetric Reciprocal Bracket Lemma ($\frac{(\ell-d)/2}{w(\ell-d)} + \frac{(\ell+d)/2}{w(\ell+d)} = \frac{1}{w}$) to prove $f(\mathcal{L}_k, \mathcal{U}_\ell) \le 2k\ell$ for ALL $k \ge 4$ and ALL $\ell \ge \max(4k, k^2-k+2)$ (beating Theorem 4.4's $3k\ell$ and $\ell \ge k^2$). Case 2 ($\Delta(1)=\Delta(2)=R$) fits entirely inside $[1, (k+1)\ell]$ (matching Open Problem 5.1!), and Case 3 ($\Delta(1)=R, \Delta(2)=B$) collapses Cases 3 & 4 via a single complete-residue-mod-4 argument.
2. **Genuine Proof-Threshold Bug & Cubic Repair of Theorem 3.3:** Exposed three negative-multiplicity failures of the paper's $K' = \max(K, 2(\ell^2-\ell))$ (up to $k=29$ at $\ell=3$, $k=71$ at $\ell=4$, $k=139$ at $\ell=5$) and proved the corrected cubic threshold $K'_{\mathrm{corr}}(\ell) = \max(K, (\ell+1)(\ell^2+\ell-2))$ universally in Lean 4; certified exact $\alpha(2..6) = 1, 1/2, 1/6, 1/12, 1/60$.
3. **Complete Algebraic Audit:** Verified all identities of Lemma 2.4, Theorem 3.2, Theorem 3.3, Theorem 4.1, Remark 4.2, and Lemma 2.3.
4. **16 Certified Table Values + NEW $f(\mathcal{L}_2, \mathcal{U}_{11}) = 25$:** Independently certified 16 entries across Tables 1–5 and computed the new beyond-paper exact value $f(\mathcal{L}_2, \mathcal{U}_{11}) = 25 = 2\cdot 11 + 3$ (sharply attaining Remark 4.2 at prime $23$).
