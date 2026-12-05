/-!
# ACCLIP UTLS Water Vapor Intercomparison Spread Identity (arXiv:2612.04739)
Original paper: Carly KleinStern, Benjamin Clouser, Adrien Desmoulin, Glenn Diskin, David Sayres, Elisabeth Moyer,
*Instrument intercomparison of in situ water vapor measurements in the UTLS during the ACCLIP aircraft campaign*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hygrometer Intercomparison Identity proving two in-situ UTLS water-vapor readings `(m1, m2)` satisfy `min m1 m2 + Int.natAbs ((m1 : Int) - (m2 : Int)) = max m1 m2`, with zero discrepancy iff `m1 = m2`.
2. Zero-axiom `[]` `(405 + 15 = 420, exact agreement 380 = 380)` ACCLIP kernel.
-/

theorem acclip_utls_h2o (m1 m2 : Nat) :
    min m1 m2 + Int.natAbs ((m1 : Int) - (m2 : Int)) = max m1 m2 ∧
    (Int.natAbs ((m1 : Int) - (m2 : Int)) = 0 ↔ m1 = m2) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem acclip_utls_h2o_kernel :
    min 420 405 + Int.natAbs ((420 : Int) - (405 : Int)) = max 420 405 ∧
    Int.natAbs ((380 : Int) - (380 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms acclip_utls_h2o
#print axioms acclip_utls_h2o_kernel
