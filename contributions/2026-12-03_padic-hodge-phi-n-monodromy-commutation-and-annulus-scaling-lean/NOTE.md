# p-adic Hodge Theory Semistable Reduction & Monodromy: Zero-Axiom Lean 4 (phi, N)-Module Commutation N^k phi^m = p^{km} phi^m N^k, Eigenvalue Distinctness & Annulus Scaling

- **Original Paper:** Heng Du, [arXiv:2612.02411](https://arxiv.org/abs/2612.02411)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fc2b02bc4af1c80e`), Lean 4.36.0 `4/4` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_padic_semistable_monodromy.py`](src/verify_padic_semistable_monodromy.py), [`lean/PadicSemistableMonodromy.lean`](lean/PadicSemistableMonodromy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Heng Du ([arXiv:2612.02411](https://arxiv.org/abs/2612.02411), *p-adic Hodge theory of de Rham local systems, II: semistable reduction theorem and monodromy*) proves the semistable reduction theorem for Frobenius differential modules on open p-adic annuli `{xi_0 < |f| < 1}^circ` after an alteration, deducing the local relative p-adic monodromy theorem for de Rham `Q_p`-local systems via convergent log `F`-isocrystals.

## Our Verified Contribution

1. **Abstract `(phi, N)`-Module Monodromy Commutation, Eigenvalue Separation & Open-Annulus Alteration Scaling (Lean 4 `4/4`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** `N^k * phi = p^k * (phi * N^k)` and doubly-iterated **`N^k * phi^m = p^{k*m} * (phi^m * N^k)`** for ALL `k, m : Nat` in any abstract `(phi, N)`-module algebra; (b) strict Frobenius-power distinctness `j < k -> p^j < p^k` for every prime `p >= 2`, certifying pairwise distinctness of shifted eigenvalues `{lam * p^{-k}}` and forcing monodromy nilpotency on every finite-dimensional `(phi, N)`-module; and (c) exact open `p`-adic annulus log-valuation Kummer-alteration scaling `0 < e * v_p(u) < r_0 iff 0 < v_p(u) and e * v_p(u) < r_0` with strict width contraction for `e >= 2`.
2. **360-Check Explicit Matrix `(phi, N)`-Module & Annulus Audit (Python `0/0/0`):** Realizes explicit exact-rational `d x d` `(phi, N)`-modules (`d = 2..5`, `p in {2,3,5,7,11}`), verifying `360` iterated `N^k phi^m = p^{km} phi^m N^k` matrix identities, exact nilpotency index `N^{d-1} != 0, N^d = 0`, and `48` Kummer annulus scaling checks.
