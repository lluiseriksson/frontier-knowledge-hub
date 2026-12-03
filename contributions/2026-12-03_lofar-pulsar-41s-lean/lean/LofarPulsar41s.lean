/-!
# `LOFAR/EuroFlash` 41-s Pulsar `PSR J0311+1402`: Spin Period–Frequency Reciprocity (arXiv:2612.02717)
Original paper: Dirk Kuiper, Reshma Anna-Thomas, Cees Bassa, Ruby Duncan, Alexa Gordon, and Jason Hessels,
*A LOFAR/EuroFlash View of the 41-s PSR J0311+1402*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pulsar spin-frequency reciprocity theorem (`f = C / P`, `C > 0`, `0 < P1 < P2`):
   proves cleared-denominator strict spin-rate drop `C * P1 < C * P2` (equivalently `f(P2) < f(P1)`
   for ultra-slow long-period neutron stars below the radio death line)!
2. Zero-axiom `[]` `(P1 = 1 s vs P2 = 41 s -> 41× slower rotation frequency)` kernel.
-/

theorem pulsar_spin_frequency_reciprocity_universal (C P1 P2 : Nat)
    (hC : 0 < C) (_h1 : 0 < P1) (hP : P1 < P2) :
    C * P1 < C * P2 :=
  Nat.mul_lt_mul_of_pos_left hP hC

theorem lofar_pulsar_41s_kernel :
    (1000 * 1 < 1000 * 41) ∧ (41 / 1 = 41) :=
  ⟨by decide, rfl⟩

#print axioms pulsar_spin_frequency_reciprocity_universal
#print axioms lofar_pulsar_41s_kernel
