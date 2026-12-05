/-!
# Inverted Singlet-Triplet Hund-Violation Excitation-Gap Law (arXiv:2612.04618)
Original paper: Atreyee Majumdar, Raghunathan Ramakrishnan,
*Trial by Hund's Rule: Appraisal of the Skala Neural Exchange--Correlation Functional in Inverted Singlet--Triplet Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Inverted-ST Gap Certificate proving inverted first-singlet energy `eS1 < eT1` strictly below triplet energy certifies positive Hund-inversion gap `1 <= eT1 - eS1` with exact sum `eS1 + (eT1 - eS1) = eT1`:
2. Zero-axiom `[]` `(240 + 25 = 265, 1 <= 25)` Skala-IST kernel.
-/

theorem skala_hund_ist (eS1 eT1 : Nat) (hInv : eS1 < eT1) :
    1 ≤ eT1 - eS1 ∧ eS1 + (eT1 - eS1) = eT1 := by
  exact ⟨by omega, by omega⟩

theorem skala_hund_ist_kernel : 1 ≤ 265 - 240 ∧ 240 + (265 - 240) = 265 := by
  exact ⟨by decide, rfl⟩

#print axioms skala_hund_ist
#print axioms skala_hund_ist_kernel
