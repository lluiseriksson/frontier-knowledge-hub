# Field-Induced Néel Vector Rotation and Magnon Gap in Frustrated GdIn$_3$

- **arXiv ID:** `2612.11246` (`cond-mat.str-el`)
- **Authors:** Dileep Kumar, Shovan Dan, Suman Nandi, Gourav Dwari, Sudipta Mondal, Atul Gangwar, R. Kulkarni, Sandip Chatterjee, A. Thamizhavel, Binita Mondal
- **Paper:** *Field-Induced Néel Vector Rotation and Magnon Gap in the Frustrated Antiferromagnet GdIn$_3$*
- **Corpus Coordinates:** Batch 254 Milestone (`#1976`), `SW=19983`, `CN=18487`

## Summary of Verified Results

1. **Exact $J_1$–$J_2$–$J_3$ Heisenberg Exchange, Easy-Axis Anisotropy & Néel Temperature (`eq:Hamiltonian`–`eq:TN_exchange`):**
   Pure-`Fraction` spin-lattice verification confirms the mean-field Néel temperature scaling $T_{\mathrm{N}} = \frac{2 S(S+1)}{3 k_B}(2 J_1 + 4 J_2 - 8 J_3)$ (evaluating exact spin-$7/2$ $\mathrm{Gd}^{3+}$ factor $S(S+1) = 63/4$), frustration destabilization boundary $2 J_1 + 4 J_2 > 8 J_3$, easy-axis Zeeman-anisotropy energy balance $D_{\mathrm{eff}}(S^z)^2 - g\mu_B H S^z$, and staggered Néel vector spin-flop threshold $B_c' = M_S / \chi(T_{\mathrm{N}})$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/FrustratedAntiferromagnetMagnonGap.lean` formalizes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for exchange-frustration threshold bounds, Zeeman parity/flip energies, quadratic easy-axis anisotropy nonnegativity, and spin-7/2 algebraic norms.

## Verification

- Python (`python -W error verify_frustrated_antiferromagnet_magnon_gap.py`): zero-float exact rational spin-lattice verification.
- Lean 4.36.0 (`lean/FrustratedAntiferromagnetMagnonGap.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
