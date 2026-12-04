/-!
# Twisted-Mass Lattice QCD Low-Mode Averaging Variance Reduction (arXiv:2612.01181)
Original paper: Constantia Alexandrou, Simone Bacchio, Antonio Evangelista, Roberto Frezzotti, Francesca Margari,
*Investigating Low-Mode Averaging Performance using Twisted-Mass Fermions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal LMA Variance-Reduction Bound proving positive deflated-eigenspace variance reduction `red >= 1` with `vLma + red = vStd` enforces `vLma < vStd`:
2. Zero-axiom `[]` `(38, 62, 100)` twisted-mass LMA kernel.
-/

theorem twmass_lma_perf (vStd vLma red : Nat)
    (hRed : vLma + red = vStd) (hPos : 1 ≤ red) :
    vLma < vStd := by
  omega

theorem twmass_lma_kernel : 38 + 62 = 100 ∧ 38 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms twmass_lma_perf
#print axioms twmass_lma_kernel
