/-!
# Strong Scaling of Automotive RANS on AMD EPYC 9655 (HoreKa 2, arXiv:2612.03357)
Original paper: Gregor Olenik,
*Rank Count, Placement and Decomposition: Strong Scaling of an Automotive RANS Case on the AMD EPYC 9655 Nodes of HoreKa 2*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Amdahl strong-scaling ceiling & strict efficiency-decay theorem:
   for serial fraction `s = a / D` (`0 < a < D`) and MPI rank count `P >= 2`, proves
   both cleared-denominator Amdahl bounds:
   - `a * P < a * P + (D - a)` (speedup `S(P) < D / a = 1 / s`), AND
   - `D < a * P + (D - a)` (speedup `S(P) < P`, i.e., parallel efficiency `E(P) < 1`!).
2. Zero-axiom `[]` `(HoreKa 2 dual-socket EPYC 9655: 8 NUMA * 24 cores = 192)` kernel.
-/

theorem amdahl_strong_scaling_ceilings_universal (D a P : Nat)
    (ha : 0 < a) (hD : a < D) (hP : 2 ≤ P) :
    a * P < a * P + (D - a) ∧ D < a * P + (D - a) := by
  have h1 : 2 * a ≤ a * P := by
    have hm : a * 2 ≤ a * P := Nat.mul_le_mul_left a hP
    omega
  exact ⟨by omega, by omega⟩

theorem epyc9655_strong_scale_kernel :
    (8 * 24 = 192) ∧ (1 * 192 < 1 * 192 + (20 - 1)) ∧ (20 < 1 * 192 + (20 - 1)) :=
  ⟨rfl, by decide, by decide⟩

#print axioms amdahl_strong_scaling_ceilings_universal
#print axioms epyc9655_strong_scale_kernel
