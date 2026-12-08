# Entangling Two Qubits with Unequal Couplings to a Common Cavity

- **arXiv ID:** `2612.11491` (`quant-ph`)
- **Authors:** Zheng-Hao Guo, Yi-Fan Ye, Zi-Min Li
- **Paper:** *Entangling two qubits with unequal couplings to a common cavity*
- **Corpus Coordinates:** Batch 255 (`#1981`), `SW=19988`, `CN=18492`

## Summary of Verified Results

1. **Exact Schrieffer–Wolff Second-Order Commutator Identity & Two-Qubit Entangling Matrix (`eq:sw-expansion`–`eq:effective-propagator`):**
   Pure-`Fraction` Hermitian operator algebra on dispersive unequal-coupling two-qubit cavity Hamiltonians $H = H_0 + V$ certifies the exact second-order Schrieffer–Wolff cancellation identity $V + [S, H_0] = 0 \implies [S, V] + \frac{1}{2}[S, [S, H_0]] = \frac{1}{2}[S, V]$, off-diagonal qubit-qubit flip-flop exchange generation proportional to $\frac{g_1 g_2}{2}(\frac{1}{\delta_1} + \frac{1}{\delta_2})$ even when $g_1 \ne g_2$, and unitarity preservation of rational effective propagators.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/SchriefferWolffUnequalCavity.lean` proves 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for exact SW commutator reduction (`2*sv + (-sv) = sv`), Lie bracket antisymmetry, dispersive unequal-coupling exchange symmetry, trace conservation, and Pauli-flip exchange bounds.

## Verification

- Python (`python -W error verify_schrieffer_wolff_unequal_cavity.py`): zero-float exact rational operator commutator verification.
- Lean 4.36.0 (`lean/SchriefferWolffUnequalCavity.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
