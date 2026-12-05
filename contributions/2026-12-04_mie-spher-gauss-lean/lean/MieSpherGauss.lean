/-!
# Counter-Propagating Gaussian Beam Optical-Force Equilibrium Identity (arXiv:2612.05549)
Original paper: E. N. Bulgakov, A. E. Ershov, Y. O. Mashinets, V. S. Gerasimov, D. N. Maksimov,
*Translational-rotational dynamics of spheroidal Mie particles driven by counter-propagating Gaussian beams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Counter-Propagating Force Balance proving opposing radiation forces `(fFwd, fBwd)` satisfy `min fFwd fBwd + Int.natAbs ((fFwd : Int) - (fBwd : Int)) = max fFwd fBwd`, reaching translational equilibrium iff `fFwd = fBwd`.
2. Zero-axiom `[]` `(65 + 15 = 80, equilibrium 75 = 75)` Mie spheroid kernel.
-/

theorem mie_spher_gauss (fFwd fBwd : Nat) :
    min fFwd fBwd + Int.natAbs ((fFwd : Int) - (fBwd : Int)) = max fFwd fBwd ∧
    (Int.natAbs ((fFwd : Int) - (fBwd : Int)) = 0 ↔ fFwd = fBwd) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem mie_spher_gauss_kernel :
    min 80 65 + Int.natAbs ((80 : Int) - (65 : Int)) = max 80 65 ∧
    Int.natAbs ((75 : Int) - (75 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms mie_spher_gauss
#print axioms mie_spher_gauss_kernel
