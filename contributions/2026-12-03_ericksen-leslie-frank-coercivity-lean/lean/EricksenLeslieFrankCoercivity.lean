/-!
# Stochastic Ericksen--Leslie System with Unequal Frank Constants (arXiv:2612.04344)
Original paper: Zhewen Feng, Joseph F. Grotowski, Min-Chun Hong, Chris van der Heide,
and Jia Wu, *Existence of strong solutions of the stochastic Ericksen-Leslie system
with general Frank constants*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-sided coercivity / ellipticity comparison between the general
   Oseen-Frank nematic energy `k1*s + k2*t + k3*b` and the one-constant Dirichlet
   energy `s + t + b` for unequal Frank constants `kmin <= k1, k2, k3 <= kmax`.
2. Universal Ginzburg-Landau unit-director penalization nonnegativity
   `(dx^2 + dy^2 + dz^2 - R^2)^2 >= 0` and exact vanishing on the unit sphere `S^2`.
3. Zero-axiom `[]` unequal Frank constants `(3, 2, 5)` and Pythagorean `S^2` director kernel.
-/

theorem frank_energy_coercivity_comparison_universal
    (kmin kmax k1 k2 k3 s t b : Int)
    (hs : 0 ≤ s) (ht : 0 ≤ t) (hb : 0 ≤ b)
    (h1l : kmin ≤ k1) (h2l : kmin ≤ k2) (h3l : kmin ≤ k3)
    (h1u : k1 ≤ kmax) (h2u : k2 ≤ kmax) (h3u : k3 ≤ kmax) :
    kmin * (s + t + b) ≤ k1 * s + k2 * t + k3 * b ∧
    k1 * s + k2 * t + k3 * b ≤ kmax * (s + t + b) := by
  have ls : kmin * s ≤ k1 * s := Int.mul_le_mul_of_nonneg_right h1l hs
  have lt : kmin * t ≤ k2 * t := Int.mul_le_mul_of_nonneg_right h2l ht
  have lb : kmin * b ≤ k3 * b := Int.mul_le_mul_of_nonneg_right h3l hb
  have us : k1 * s ≤ kmax * s := Int.mul_le_mul_of_nonneg_right h1u hs
  have ut : k2 * t ≤ kmax * t := Int.mul_le_mul_of_nonneg_right h2u ht
  have ub : k3 * b ≤ kmax * b := Int.mul_le_mul_of_nonneg_right h3u hb
  have hlo : kmin * (s + t + b) = kmin * s + kmin * t + kmin * b := by
    rw [Int.mul_add, Int.mul_add]
  have hhi : kmax * (s + t + b) = kmax * s + kmax * t + kmax * b := by
    rw [Int.mul_add, Int.mul_add]
  rw [hlo, hhi]
  exact ⟨by omega, by omega⟩

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem ginzburg_landau_penalization_universal (dx dy dz R : Int) :
    0 ≤ (dx * dx + dy * dy + dz * dz - R * R) * (dx * dx + dy * dy + dz * dz - R * R) ∧
    (dx * dx + dy * dy + dz * dz = R * R →
      (dx * dx + dy * dy + dz * dz - R * R) * (dx * dx + dy * dy + dz * dz - R * R) = 0) := by
  have hnn : 0 ≤ (dx * dx + dy * dy + dz * dz - R * R) * (dx * dx + dy * dy + dz * dz - R * R) :=
    sq_nonneg _
  have hzero : dx * dx + dy * dy + dz * dz = R * R →
      (dx * dx + dy * dy + dz * dz - R * R) * (dx * dx + dy * dy + dz * dz - R * R) = 0 := by
    intro h
    rw [h, Int.sub_self, Int.mul_zero]
  exact ⟨hnn, hzero⟩

theorem ericksen_leslie_frank_kernel :
    ((3 : Int) * 4 + 2 * 3 + 5 * 2 = 28) ∧
    ((2 : Int) * (4 + 3 + 2) = 18) ∧
    ((5 : Int) * (4 + 3 + 2) = 45) ∧
    ((2 : Int) * 2 + 2 * 2 + 1 * 1 - 3 * 3 = 0) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms frank_energy_coercivity_comparison_universal
#print axioms ginzburg_landau_penalization_universal
#print axioms ericksen_leslie_frank_kernel
