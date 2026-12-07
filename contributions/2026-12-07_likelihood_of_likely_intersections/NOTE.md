# Cycle #1398 — On the Likelihood of Likely Intersections

- **Source:** [arXiv:2612.07478](https://arxiv.org/abs/2612.07478) (`math.NT` / `math.AG` / `math.LO`)
- **Authors:** Gregorio Baldi, Gal Binyamini, Christopher Daw, David Urbanik
- **Scope:** Exact integer and rational (`fractions.Fraction`) verification of the Siegel modular / Torelli dimension heuristics and Arithmetic Bézout bounds of Theorems `thm:intro1`, `corMgintro`, and `arithbez`: exact dimensions $\dim \mathcal{A}_g = \frac{g(g+1)}{2}$, $\dim \mathcal{M}_g = 3g - 3$ ($g \ge 2$), Mumford–Serre $g=4$ codimension-1 intersection ($\dim\mathcal{M}_4 + 1 = 10 = \dim\mathcal{A}_4$), degree-6 Hilbert modular locus ($\dim\mathcal{M}_6 + 6 = 21 = \dim\mathcal{A}_6$), elliptic-factor locus $\mathcal{A}_{g-1} \times \mathcal{A}_1$ surplus $2g - 2 \ge 0$, Arithmetic Bézout Chow-height polynomial bound $\deg(X) h_{\mathrm{Ch}}(Y) + \deg(Y) h_{\mathrm{Ch}}(X) + 3 n^2 \deg(X)\deg(Y)$, and symplectic lattice bilinear conservation, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact integer/`Fraction`): [`verify_likelihood_of_likely_intersections.py`](verify_likelihood_of_likely_intersections.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`LikelihoodOfLikelyIntersections.lean`](lean/LikelihoodOfLikelyIntersections.lean)
