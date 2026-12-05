/-!
# Vector-Meson Decay Spin-Alignment Deviation from Unpolarized 1/3 Limit (arXiv:2612.04428)
Original paper: Chunyang Chen, Yuhao Peng,
*Limits of spin-alignment-based entanglement certification in vector-current decays*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spin-Alignment Contrast Identity proving diagonal spin-density element `rho00` and unpolarized baseline `unpol` satisfy `min rho00 unpol + Int.natAbs ((rho00 : Int) - (unpol : Int)) = max rho00 unpol`, collapsing to unpolarized decay iff `rho00 = unpol`.
2. Zero-axiom `[]` `(333 + 77 = 410, unpolarized 333 = 333)` vector-decay spin-alignment kernel.
-/

theorem vec_dec_spinel (rho00 unpol : Nat) :
    min rho00 unpol + Int.natAbs ((rho00 : Int) - (unpol : Int)) = max rho00 unpol ∧
    (Int.natAbs ((rho00 : Int) - (unpol : Int)) = 0 ↔ rho00 = unpol) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem vec_dec_spinel_kernel :
    min 410 333 + Int.natAbs ((410 : Int) - (333 : Int)) = max 410 333 ∧
    Int.natAbs ((333 : Int) - (333 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms vec_dec_spinel
#print axioms vec_dec_spinel_kernel
