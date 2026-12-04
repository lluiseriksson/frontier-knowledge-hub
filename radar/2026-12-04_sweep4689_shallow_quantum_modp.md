# Sweep #4689 — Shallow Quantum Circuits Beat Prime Modular Circuits (`arXiv:2612.06204`, Cycle #315)

- **Date:** 2026-12-04
- **Authors & Paper:** Michael de Oliveira & Min-Hsiu Hsieh (Hon Hai / Foxconn Quantum Computing Research Center), *Shallow quantum circuits beat prime modular circuits*, `arXiv:2612.06204` (`cs.CC` / `quant-ph`)
- **Contribution:** [#4587 — `contributions/2026-12-04_shallow_quantum_modp/NOTE.md`](../contributions/2026-12-04_shallow_quantum_modp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4712` | **Lemma ID:** `LEM-2026-12-04-333315675`
- **Verification:** Clean pass audit — pure-stdlib zero-float $\mathbb{Q}[i, \sqrt{2}]$ & cyclotomic $\mathbb{Q}(\eta_p)$ verifier `OVERALL: ALL PASS` (`21494 ms`, SHA-256 `598226a9dd02519c5d41ddbcd73b349352d679aebba23753b95606b60abe2eff`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Binary Board & Exact Clifford+$T$ Solver (`Proposition 3.3`, `Lemma 4.1`, `Theorem 4.2`, `T1`–`T8`):** Certified $\mathbb{Q}[i,\sqrt{2}]$ identities ($E^2=I$, $G^3=-I$, $EGE=G^{-1}$), all 12 trace evaluations $\tr(\sigma(z)G^t E)$, and 7,488 exhaustive multi-turn transcripts returning zero probability on losing walks.
2. **Native Odd-Prime Qudit Solver (`Theorem 4.5`, `Lemma 4.4`, `T4`–`T9`):** Exact $\mathbb{Q}(\eta_p)$ cyclotomic certification for $p \in \{3, 5\}$ of full Weyl commutation, $U = S_p^g M_\beta H_p^\dagger S_p^g$ turn covariance, $27\times 27$ / $125\times 125$ endpoint unitarity of $U_{\mathrm{end}}$, and 4,074 exhaustive losing-push amplitude cancellations across all $(z_*, t, h)$.
3. **Razborov–Smolensky + Character Rank Lower Bound (`Lemmas 5.1–5.4`, `Theorems 5.5, 6.1`, `T10`–`T20`):** Verified 8,933 whole-block nonzero frequency patterns $1 \le \beta_a \le p$, 2-Lipschitz block-lead scoring $\Phi(\alpha)$, strict margin descent $\Phi(\alpha+\beta+\nu) < \Phi(\alpha)$, and $\exp(-\Omega(N^{1/(4d)}))$ $\AC^0[p]$ failure under $k = n$ repetition.
