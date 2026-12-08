# Degenerate Lusztig Integral Forms for Basic Classical Lie Superalgebras (`arXiv:2612.11459`)

Pure-stdlib exact superalgebra verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of modified Lusztig $\mathcal{A}$-forms $\dot{\mathcal{U}}_{\mathcal{A}}(B)$, parity-lift invariances, and signed coproduct involutions $\varpi_{\mathfrak{p}}^2(z) = (-1)^{p(\gamma)} z$ (arXiv:2612.11459):

- Exact $\mathbb{Q}/\mathbb{Z}$ verification of signed parity involutions $\varpi_{\mathfrak{p}}^2(z) = (-1)^{p(\gamma)} z$, idempotent flips $1_\mu \mapsto 1_{-\mu}$, divided-power parity lifts, and $\mathbb{Z}_2$-graded Cartan transitions.

## Files
- `verify_degenerate_lusztig_lie_superalgebras.py` — pure-stdlib exact $\mathbb{Z}_2$-graded superalgebra verifier.
- `lean/DegenerateLusztigLieSuperalgebras.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
