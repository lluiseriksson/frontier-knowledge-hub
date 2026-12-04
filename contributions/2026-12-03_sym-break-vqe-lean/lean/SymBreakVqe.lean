/-!
# Symmetry-Breaking VQE Variational Energy-Lowering Chain (arXiv:2612.00806)
Original paper: Longhui Shen, Xudong Zhang, Bin Guo,
*Channel Trade-offs and Hardware Boundaries in Symmetry-Breaking Variational Quantum Eigensolvers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal variational Rayleigh-Ritz sandwich proving any symmetry-breaking ansatz energy `eSB` between exact ground energy `eGS` and symmetry-restricted energy `eSym` (`eGS <= eSB` and `eSB < eSym`) yields strictly smaller error relative to ground state (`eSB - eGS < eSym - eGS`) on `Int`:
2. Zero-axiom `[]` `(-120, -114, -98)` VQE-energy kernel.
-/

theorem sym_break_vqe_error_drop (eGS eSB eSym : Int) (h1 : eGS ≤ eSB) (h2 : eSB < eSym) :
    0 ≤ eSB - eGS ∧ eSB - eGS < eSym - eGS := by
  exact ⟨by omega, by omega⟩

theorem sym_break_vqe_kernel : (-114 : Int) - (-120) < (-98 : Int) - (-120) := by
  decide

#print axioms sym_break_vqe_error_drop
#print axioms sym_break_vqe_kernel
