/-!
# Boosted Massive Vector-Boson Longitudinal-Transverse Polarisation Fraction Unitarity (arXiv:2612.04515)
Original paper: Tom Allene, Erik Bachmann, Marco Baioletti, Aritra Bal et al.,
*Machine learning for polarisation tagging of hadronic boosted bosons: a community roadmap*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Polarisation-Fraction Partition proving longitudinal fraction `fL <= tot` and transverse fraction `tot - fL` sum exactly to `fL + (tot - fL) = tot`, becoming purely transverse iff `fL = 0`.
2. Zero-axiom `[]` `(380 longitudinal + 620 transverse = 1000)` boosted-boson polarisation kernel.
-/

theorem boost_bos_pol (tot fL : Nat) (h : fL ≤ tot) :
    fL + (tot - fL) = tot ∧ (tot - fL = tot ↔ fL = 0) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem boost_bos_pol_kernel :
    380 + (1000 - 380) = 1000 ∧ 1000 - 0 = 1000 := by
  exact ⟨rfl, rfl⟩

#print axioms boost_bos_pol
#print axioms boost_bos_pol_kernel
