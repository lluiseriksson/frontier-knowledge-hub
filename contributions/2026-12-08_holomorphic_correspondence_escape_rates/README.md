# Research Pack: arXiv:2612.10956 (`HolomorphicCorrespondenceEscapeRates`)

- **Paper:** `arXiv:2612.10956` (`math.DS`)
- **Title:** Dynamics of Holomorphic Correspondences with Holes
- **Authors:** Sathi Trikkadeeri Mana, Bharath Krishna Seshadri, Sharvari Neetin Tikekar
- **Sweep / Cycle:** `SW=19940` / `Cycle #1933` / `OPP-2026-12-08-19970`

## Summary of Exact-Q & Constructive Lean Content
We formalize the finite-state symbolic/set-theoretic dynamics and exact measure identities for holomorphic correspondences with holes: the decreasing survivor set recursion $W_n(H) = X \setminus \bigcup_{i=0}^n (F^i)^\dagger(H) = \{z \in W_{n-1} : F(z) \subset W_{n-1}\}$ (`lem:W_n_formulae`), monotonicity of escape rates $\rho(H_1) \le \rho(H_2)$ for $H_1 \subseteq H_2$ and invariance/subadditivity under correspondence preimages (`thm:prop_erate`), and exact dyadic rational Dinh--Sibony equilibrium measures $\mu_{G_{(2,2)}}(2^{i/2^q} < |z| < 2^{j/2^q}) = \frac{j - i}{2^q}$ on the rational semigroup Julia annulus (`lem:holeinJulia`) in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_holomorphic_correspondence_escape_rates.py` — Pure-stdlib zero-float exact rational & set-dynamics verifier.
- `lean/HolomorphicCorrespondenceEscapeRates.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
