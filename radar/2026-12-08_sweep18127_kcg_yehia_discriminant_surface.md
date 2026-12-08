# Sweep #18127 — KCGY Discriminant Surface & Elliptic Curve Parametrization (`arXiv:2612.07849`, Cycle #1455)

- **Date:** 2026-12-08
- **Paper:** *The Discriminant Surface of the Integrable Kovalevskaya-Goryachev-Chaplygin-Yehia Case in Rigid Body Dynamics*, `arXiv:2612.07849` (`nlin.SI`)
- **Contribution:** [#16955 — `contributions/2026-12-08_kcg_yehia_discriminant_surface/NOTE.md`](../contributions/2026-12-08_kcg_yehia_discriminant_surface/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18157` | **Lemma ID:** `LEM-2026-12-08-333316814`
- **Verification:** **CLEAN PASS** — exact Q spectral discriminant, Jacobian=8s^2, D1/D2 & elliptic map verifier (SHA-256 `2b36488b4113f2d60bb04b23991e4e484911274998cef89b117ad1eb75334592`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact spectral curve polynomial factorization `-4*s*R(s) = w^2 - a^4*P(s)*Q(s)` verified identically in Q across rational parameter families.
- Jacobian `det d(w, w_s)/d(f, h) = 8*s^2 != 0` gives unique Theorem 1 parametrization `(f(s,w), h(s,w))` solving `R(s) = R'(s) = 0`.
- Exceptional singular loci `(c1^2 - c2^2)*c4 = 2*c1*c2*c3` (P multiple root) and `Delta_Q = 16*delta*lam^2 = 0` (`delta*lam = 0`) formalized.
