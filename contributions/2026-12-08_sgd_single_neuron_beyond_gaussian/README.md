# Research Pack: arXiv:2612.11027 (`SgdSingleNeuronBeyondGaussian`)

- **Paper:** `arXiv:2612.11027` (`stat.ML`)
- **Title:** When Does SGD Learn a Single Neuron beyond Gaussian Inputs?
- **Authors:** Robin Young
- **Sweep / Cycle:** `SW=19943` / `Cycle #1936` / `OPP-2026-12-08-19973`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural concentration, Stein-cumulant, and incoherence norm inequalities driving projected SGD convergence for a single neuron with non-Gaussian product inputs: the componentwise Stein cancellation remainder $|R| \le C (1 + \beta_4) \|h'''\|_\infty \frac{B_w^2}{d}$ (`lem:stein`), the uniform monotone-activation correlation lower bound $\mathbb{E}[\sigma'(u)\sigma'(v)] \ge \frac{1}{2} c_{\min}^2$ (`lem:msigma`), and exact $B$-spread vs $\ell_4$-incoherence duality $\|w\|_4^4 = \sum_{j=1}^d w_j^4 \le \|w\|_\infty^2 \|w\|_2^2$ (`cor:deloc`, `thm:symmetric`) in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_sgd_single_neuron_beyond_gaussian.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/SgdSingleNeuronBeyondGaussian.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
