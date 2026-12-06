# Happel's Question, Han's Conjecture, and `\tau`-Hochschild (Co)Homology

- **arXiv:** [2509.05135](https://arxiv.org/abs/2509.05135)
- **Authors:** Claude Cibils, Marcelo Lanzilotta, Eduardo N. Marcos, Andrea Solotar
- **Domain:** Representation Theory of Algebras, Homological Algebra & Hochschild Cohomology
- **Theorem Target (`#1057`):** Theorem `dim tau HH`, Infinite `(+ / co+)` Global Dimension Equivalences, and Radical-Square / BGMS Counterexample Analysis (*Happel's question, Han's conjecture and tau-Hochschild (co)homology*)

## Core Results Captured

1. **Exact Dimension Formula Relating `\tau`-Hochschild and Ordinary Hochschild `(Co)Homology` (Theorem `dim tau HH`):**
   Introduces `\tau`-Hochschild (co)homology via Iyama's higher Auslander-Reiten translate, proves Morita invariance (showing derived invariance fails), and proves for any bound quiver algebra `\Lambda = kQ/I` and bimodule `X` (`n >= 1`):
   `\dim_k HH^n_\tau(\Lambda, X) = (-1)^n ( \sum_{i=0}^{n-1} (-1)^{i+1} \dim_k HH^i(\Lambda, X) + \sum_{i=0}^n \sum_{x,y \in Q_0} (-1)^i \dim_k(yXx) \dim_k \mathrm{Tor}_i^\Lambda(k_y, {}_x k) )`,
   and the exact dual formula for `\dim_k HH_n^\tau(\Lambda, X)`.
2. **Sharp Vanishing & Resolution of BGMS Counterexamples (`\mathrm{gldim}(\Lambda) = d`):**
   When `\mathrm{gldim}(\Lambda) = d < \infty`, `\tau`-Hochschild (co)homology vanishes above degree `d` and `HH_d^\tau(\Lambda) = 0` (`HH_n^\tau(\Lambda) = 0` for all `n >= 1` on acyclic quivers). Crucially, for Buchweitz-Green-Madsen-Solberg's famous local algebras (infinite global dimension yet `HH^{\ge 3} = 0`, contradicting Happel's converse), `\tau`-Hochschild cohomology remains infinite!
3. **Equivalence with Infinite `(+)` and `(\mathrm{co}+)` Global Dimension:**
   Proves a bound quiver algebra `\Lambda` has infinite `+` (resp. `\mathrm{co}+`) global dimension iff `HH_*^\tau(\Lambda)` (resp. `HH^*_\tau(\Lambda)`) is infinite, directly tying Han's conjecture and Happel's question to connected Peirce Tor-growth.

## Verification Artifacts

- `verify_cibils_solotar_tau_hochschild.py`: Zero-float stdlib Python check verifying (1) Theorem `dim tau HH` alternating Euler identity across Happel minimal projective cochain complexes `A_i(X)` / `B_i(X)` on truncated quiver/radical-square algebras `\Lambda = kQ/J^2` (`Q = C_m` oriented cycles & `A_m` quivers), and (2) exact `Tor_i^\Lambda(k_y, {}_x k)` periodic growth showing `\dim HH^*_\tau` exceeds `\dim HH^*` and vanishes above acyclic finite global dimension `d`.
- `CibilsSolotarTauHochschild.lean`: Lean 4.36.0 formalization of 20 Happel minimal resolution Euler sums, radical-square quiver Tor indices, and finite global dimension bounds (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
