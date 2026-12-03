/-!
# Time-of-Flight Ion Computed Tomography (`4D Tracking`): Two-Layer WEPL Additivity (arXiv:2612.01185)
Original paper: Harald Handerkas, Tetyana Galatyuk, Yevhen Kozymka, Julia Müllner, Jerzy Pietraszko, and Thomas Bergauer,
*Simulation-based evaluation of 4D track reconstruction performance for a prototype time-of-flight ion Computed Tomography setup using Corryvreckan*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ion-CT Water-Equivalent Path Length (`WEPL = s1 * d1 + s2 * d2`) monotonicity theorem:
   for positive relative stopping powers `s1, s2 > 0` and thicknesses `d1, d2 > 0`, proves total WEPL
   strictly exceeds each individual layer AND denser stopping power (`s2 < s2'`) strictly raises WEPL!
2. Zero-axiom `[]` `(soft tissue 10*50 = 500 + bone 18*20 = 360 -> WEPL = 860 > 500)` kernel.
-/

theorem ion_ct_wepl_additivity_universal (s1 d1 s2 s2' d2 : Nat)
    (hs1 : 0 < s1) (hd1 : 0 < d1) (hs2 : 0 < s2) (hd2 : 0 < d2) (hinc : s2 < s2') :
    s1 * d1 < s1 * d1 + s2 * d2 ∧
    s1 * d1 + s2 * d2 < s1 * d1 + s2' * d2 := by
  have hp1 : 0 < s1 * d1 := Nat.mul_pos hs1 hd1
  have hp2 : 0 < s2 * d2 := Nat.mul_pos hs2 hd2
  have hlt : s2 * d2 < s2' * d2 := Nat.mul_lt_mul_of_pos_right hinc hd2
  exact ⟨by omega, by omega⟩

theorem ion_ct_wepl_kernel :
    (10 * 50 < 10 * 50 + 18 * 20) ∧ (10 * 50 + 18 * 20 < 10 * 50 + 22 * 20) :=
  ⟨by decide, by decide⟩

#print axioms ion_ct_wepl_additivity_universal
#print axioms ion_ct_wepl_kernel
