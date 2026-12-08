# Joint Nevanlinna Counting and Essential Norms on Hardy Spaces (`arXiv:2612.11513`)

Pure-stdlib exact rational Hardy–Stein identity verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of composition-operator differences $C_\varphi - C_\psi$ on $H^p$ (arXiv:2612.11513):

- Exact verification of $\|F\|_{H^2}^2 = |F(0)|^2 + 2\mathcal{N}_2(F)$, scaling $\mathcal{N}_2(sF) = s^2 \mathcal{N}_2(F)$, and test-kernel exponents $p t - 1 > 0$.
- Exact sign separation of the essential-norm weight exponent $p - 2$ at the Hilbert boundary $p = 2$.

## Files
- `verify_joint_nevanlinna_composition_hardy.py` — pure-stdlib zero-float Hardy–Stein verifier.
- `lean/JointNevanlinnaCompositionHardy.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
