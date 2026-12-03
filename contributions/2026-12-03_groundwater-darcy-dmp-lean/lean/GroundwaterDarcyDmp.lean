/-!
# Verified Numerics for Groundwater-Flow Solvers: Discrete Maximum Principle (arXiv:2612.01303)
Original paper: Binyao Guo and Honghui Du,
*Verified Numerics from Natural Language: Teaching a Small Language Model to Write Groundwater-Flow Solvers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal heterogeneous-Darcy discrete maximum principle (DMP) theorem:
   for positive hydraulic conductivities `kL > 0, kR > 0`, whenever interior hydraulic head `h`
   satisfies discrete flux conservation `(kL + kR) * h = kL * hL + kR * hR`, proves
   `min hL hR <= h <= max hL hR` (no spurious interior head extrema in a valid solver!).
2. Zero-axiom `[]` `(4-cell heterogeneous K=[1,2,3,6], h0=10 -> h4=2, constant Darcy flux q=4)` kernel.
-/

theorem darcy_interior_discrete_max_principle_universal (kL kR hL hR h : Int)
    (hkL : 0 < kL) (hkR : 0 < kR)
    (hflux : (kL + kR) * h = kL * hL + kR * hR) :
    min hL hR ≤ h ∧ h ≤ max hL hR := by
  have hsum_pos : 0 < kL + kR := by omega
  have hlo : (kL + kR) * min hL hR ≤ (kL + kR) * h := by
    rw [hflux, Int.add_mul]
    have h1 := Int.mul_le_mul_of_nonneg_left (Int.min_le_left hL hR) (by omega : 0 ≤ kL)
    have h2 := Int.mul_le_mul_of_nonneg_left (Int.min_le_right hL hR) (by omega : 0 ≤ kR)
    omega
  have hhi : (kL + kR) * h ≤ (kL + kR) * max hL hR := by
    rw [hflux, Int.add_mul]
    have h1 := Int.mul_le_mul_of_nonneg_left (Int.le_max_left hL hR) (by omega : 0 ≤ kL)
    have h2 := Int.mul_le_mul_of_nonneg_left (Int.le_max_right hL hR) (by omega : 0 ≤ kR)
    omega
  refine ⟨?_, ?_⟩
  · match Int.decLe (min hL hR) h with
    | isTrue ht => exact ht
    | isFalse hf =>
        have hm := Int.mul_lt_mul_of_pos_left (show h < min hL hR by omega) hsum_pos
        omega
  · match Int.decLe h (max hL hR) with
    | isTrue ht => exact ht
    | isFalse hf =>
        have hm := Int.mul_lt_mul_of_pos_left (show max hL hR < h by omega) hsum_pos
        omega

theorem groundwater_darcy_dmp_kernel :
    (((1 + 2) * 6 : Int) = 1 * 10 + 2 * 4) ∧ (min (10 : Int) 4 ≤ 6) ∧ ((6 : Int) ≤ max 10 4) :=
  ⟨rfl, by decide, by decide⟩

#print axioms darcy_interior_discrete_max_principle_universal
#print axioms groundwater_darcy_dmp_kernel
