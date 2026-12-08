# Hodge Correlator Twistor Connection and the Elliptic KZB Connection (`arXiv:2612.11537`)

Pure-stdlib exact rational Fay-trisecant & $\mathfrak{sl}_2$ bracket verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Kronecker/Jacobi forms and Maurer–Cartan flatness (arXiv:2612.11537):

- Exact rational verification of symmetry $F(\xi,\eta)=F(\eta,\xi)$, odd parity $-F(-\xi,-\eta)$, and the Fay trisecant identity on $F_0(\xi,\eta) = 1/\xi + 1/\eta$.
- Exact $2 \times 2$ $\mathfrak{sl}_2$ Chevalley bracket relations $[H, E] = 2E$, $[H, F] = -2F$, $[E, F] = H$.

## Files
- `verify_hodge_correlator_twistor_elliptic_kzb.py` — pure-stdlib zero-float Fay & Lie-bracket verifier.
- `lean/HodgeCorrelatorTwistorEllipticKzb.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
