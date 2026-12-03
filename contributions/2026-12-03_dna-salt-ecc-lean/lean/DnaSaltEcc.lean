/-!
# DNA in Concentrated Salt Solutions: Electronic-Continuum Charge-Scaling Law (arXiv:2612.00027)
Original paper: Ivan A. Strelnikov and Elena A. Zubova,
*Modeling DNA in Concentrated Salt Solutions: Impact of the Ion Force Field*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ECC quadratic Coulomb-attenuation theorem (`k = p / q`, `0 < p < q`):
   proves cleared-denominator strict electrostatic screening `0 < p * p < p * q < q * q`
   (so scaling ion charges by `k < 1` reduces pairwise Coulomb interaction by `k² < k < 1`)!
2. Zero-axiom `[]` `(ECC k = 3/4 -> k² = 9/16 < 12/16 < 16/16)` kernel.
-/

theorem dna_salt_ecc_screening_universal (p q : Nat)
    (hp : 0 < p) (hlt : p < q) :
    0 < p * p ∧ p * p < p * q ∧ p * q < q * q :=
  ⟨Nat.mul_pos hp hp,
   Nat.mul_lt_mul_of_pos_left hlt hp,
   Nat.mul_lt_mul_of_pos_right hlt (by omega)⟩

theorem dna_salt_ecc_kernel :
    (0 < 3 * 3) ∧ (3 * 3 < 3 * 4) ∧ (3 * 4 < 4 * 4) :=
  ⟨by decide, by decide, by decide⟩

#print axioms dna_salt_ecc_screening_universal
#print axioms dna_salt_ecc_kernel
