# Cycle 1410 — Mathias Forcing and Hyperfiniteness

- **arXiv ID**: `2612.07318` (`math.LO`)
- **Author**: Ben-Zion Weltsch
- **Title**: *Mathias Forcing and Hyperfiniteness*

## Key Mathematical Structure
1. **Mathias Conditions & Extension Order (`\mathbb{M}`, `\mathbb{M}_U`)**: Conditions are pairs `(s, A)` with `s \subseteq \omega` finite, `A \subseteq \omega` infinite, and `\max(s) < \min(A)`; `(s, A) \leq (t, B)` iff `s` end-extends `t` (`s \cap (\max(t) + 1) = t`), `A \subseteq B`, and `s \setminus t \subseteq B \setminus A`, with direct extension `\leq^*` when `s = t`.
2. **Pure Decision & Combinatorial Genericity (`lemma: pure decision`, `prop: genericity criterion`, `lemma: germs`)**: Over any Ramsey ultrafilter `U`, `\mathbb{M}_U` enjoys pure decision (`q \leq^* p`), Mathias reals decompose via `\mathbb{M} \cong P(\omega)/\mathrm{Fin} * \dot{\mathbb{M}}_{\dot{U}}`, and finite-difference germs coincide (`g[x] =^* h[x] \iff g_* U_x = h_* U_x \iff \{n : g(n)=h(n)\} \in U_x`).
3. **Pawlikowski-Stadnicki Interval Decomposition (`thm: polish special case`)**: Using `n_A^- = \max(A \cap n)` and `n_A^+ = \min(A \setminus (n + 1))`, subreals in `M[r]` are trapped modulo finite sets inside `\bigcup_{n \in r \setminus s} [n_A^-, n_A^+)`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, pure stdlib, zero float): [verify_mathias_forcing_hyperfiniteness.py](verify_mathias_forcing_hyperfiniteness.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [MathiasForcingHyperfiniteness.lean](lean/MathiasForcingHyperfiniteness.lean)
