# Nested Lattice Coding for Gaussian Rate–Distortion–Perception (`arXiv:2612.11440`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of nested lattice sublattices $\Lambda_{c,d} \subseteq \Lambda_{f,d}$, blocklength scaling $N = k m d$, and excess RDP distortion–perception tradeoffs (arXiv:2612.11440):

- Exact $\mathbb{Q}$ verification of nested integer/checkerboard lattices ($k\mathbb{Z}^d \subseteq \mathbb{Z}^d$, $D_4$ scalings), Voronoi volume ratios $V(\Lambda_c)/V(\Lambda_f) = m^d$, and exact surplus MSE tradeoff $D_0(R) + [\sqrt{P_0(R,C)} - \sqrt{P}]_+^2$.

## Files
- `verify_nested_lattice_rdp_gaussian.py` — pure-stdlib zero-float nested lattice RDP verifier.
- `lean/NestedLatticeRdpGaussian.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
