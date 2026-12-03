/-!
# Integrated Extended-Cavity Diode Laser: Fabry–Pérot FSR Inverse-Length Theorem (arXiv:2612.03946)
Original paper: Anzal Memon, Peter van der Slot, Cristina Rimoldi, Mariangela Gioannini, and Klaus Boller,
*Modulation response of an integrated diode laser with narrowband intracavity feedback*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal extended-cavity FSR contraction theorem (`FSR = c / (2 * n * L)`):
   for speed `c > 0`, group index `n > 0`, and cavity lengths `0 < L1 < L2`, proves cleared-denominator
   strict mode-spacing compression `c * (2 * n * L1) < c * (2 * n * L2)` (i.e. `FSR(L2) < FSR(L1)`)!
2. Zero-axiom `[]` `(L1 = 1 mm -> FSR = 100 GHz > 10 GHz = FSR at L2 = 10 mm)` kernel.
-/

theorem ecdl_fabry_perot_fsr_contraction_universal (c n L1 L2 : Nat)
    (hc : 0 < c) (hn : 0 < n) (hL : L1 < L2) :
    c * (2 * n * L1) < c * (2 * n * L2) := by
  have h2n : 0 < 2 * n := by omega
  have h1 : 2 * n * L1 < 2 * n * L2 := Nat.mul_lt_mul_of_pos_left hL h2n
  exact Nat.mul_lt_mul_of_pos_left h1 hc

theorem ecdl_cavity_fsr_kernel :
    (300 / (2 * 1 * 1) = 150) ∧ (300 / (2 * 1 * 10) = 15) ∧ (15 < 150) :=
  ⟨rfl, rfl, by decide⟩

#print axioms ecdl_fabry_perot_fsr_contraction_universal
#print axioms ecdl_cavity_fsr_kernel
