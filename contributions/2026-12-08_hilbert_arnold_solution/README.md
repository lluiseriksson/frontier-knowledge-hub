# A Solution of the Hilbert-Arnold Problem (`arXiv:2612.11525`)

Pure-stdlib exact codimension & grid-covering verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of neutral-return closure bounds in the Hilbert–Arnold theorem (arXiv:2612.11525):

- Residual dimension identity `(N + b) - 2*b = N - b` and emptiness criterion `2*b > N` from Theorem `closure`.
- Discrete grid-covering bound `delta^{-e} <= delta^{-N}` (`0 <= e <= N`) from Lemma `gridlemma` and rational margin positivity `h^2 > 0`.

## Files
- `verify_hilbert_arnold_solution.py` — pure-stdlib zero-float codimension & covering verifier.
- `lean/HilbertArnoldSolution.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
