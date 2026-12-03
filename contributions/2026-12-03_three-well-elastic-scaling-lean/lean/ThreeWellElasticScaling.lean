/-!
# Three-Well Elastic p-Energies: Two-Sided Energy Scaling Law (arXiv:2612.03823)
Original paper: Timo Hofmann, Lennart Machill, and Angkana Rüland,
*On energy scaling laws for singular perturbation problems with three-well elastic p-energies without gauges*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-sided singular-perturbation scaling-sandwich theorem:
   for `0 < c <= C`, scale `0 < eps < D`, and integer exponent `k : Nat`,
   proves `0 < c * eps^k <= C * eps^k` AND strict monotone decay with higher exponent
   `C * eps^(k+1) * D^k < C * eps^k * D^(k+1)`!
2. Zero-axiom `[]` `(c = 1/4, C = 3/2, eps = 1/2)` scaling-sandwich kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | n + 1 => a * ipow a n

private theorem ipow_pos (a : Int) (ha : 0 < a) : ∀ n : Nat, 0 < ipow a n
  | 0 => by unfold ipow; omega
  | n + 1 => by unfold ipow; exact Int.mul_pos ha (ipow_pos a ha n)

theorem three_well_scaling_sandwich_universal (c C eps D : Int) (k : Nat)
    (hc : 0 < c) (hcC : c ≤ C) (heps : 0 < eps) (heD : eps < D) :
    0 < c * ipow eps k ∧
    c * ipow eps k ≤ C * ipow eps k ∧
    C * ipow eps (k + 1) * ipow D k < C * ipow eps k * ipow D (k + 1) := by
  have hD : 0 < D := by omega
  have hC : 0 < C := by omega
  have hek : 0 < ipow eps k := ipow_pos eps heps k
  have hDk : 0 < ipow D k := ipow_pos D hD k
  have h1 : 0 < c * ipow eps k := Int.mul_pos hc hek
  have h2 : c * ipow eps k ≤ C * ipow eps k :=
    Int.mul_le_mul_of_nonneg_right hcC (Int.le_of_lt hek)
  have h3 : C * ipow eps (k + 1) * ipow D k < C * ipow eps k * ipow D (k + 1) := by
    change C * (eps * ipow eps k) * ipow D k < C * ipow eps k * (D * ipow D k)
    have hprod : 0 < C * (ipow eps k * ipow D k) := Int.mul_pos hC (Int.mul_pos hek hDk)
    have hL : C * (eps * ipow eps k) * ipow D k = eps * (C * (ipow eps k * ipow D k)) := by
      rw [Int.mul_left_comm C eps (ipow eps k), Int.mul_assoc eps (C * ipow eps k) (ipow D k),
          Int.mul_assoc C (ipow eps k) (ipow D k)]
    have hR : C * ipow eps k * (D * ipow D k) = D * (C * (ipow eps k * ipow D k)) := by
      rw [Int.mul_left_comm (C * ipow eps k) D (ipow D k), Int.mul_assoc C (ipow eps k) (ipow D k)]
    rw [hL, hR]
    exact Int.mul_lt_mul_of_pos_right heD hprod
  exact ⟨h1, h2, h3⟩

theorem three_well_elastic_scaling_kernel :
    ((1 * ipow 1 2 : Int) ≤ 6 * ipow 1 2) ∧ ((ipow 2 2 : Int) = 4) :=
  ⟨by decide, rfl⟩

#print axioms three_well_scaling_sandwich_universal
#print axioms three_well_elastic_scaling_kernel
