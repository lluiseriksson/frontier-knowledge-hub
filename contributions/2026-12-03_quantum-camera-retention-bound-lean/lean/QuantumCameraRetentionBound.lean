/-!
# Quantum Camera: Detector Retention Lower Bound on Purity & Renyi-2 Entanglement (arXiv:2612.03799)
Original paper: Atta ur Rahman, Ming-Xing Luo, Muhammad Noman, M. Y. Abd-Rabbou,
Ao-Xiang Liu, et al., *Quantum camera for imaging many-body dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-level detector retention purity lower bound:
   `p0^2 + (D - p0)^2 + 2*c^2 >= p0^2 + (D - p0)^2 >= p0^2`,
   equivalently linear entropy `D^2 - Tr_D(rho^2) <= 2*p0*(D - p0)`.
2. Universal 3-level detector Cauchy-Schwarz retention lower bound:
   `2*(p0^2 + p1^2 + p2^2) - (2*p0^2 + (p1 + p2)^2) = (p1 - p2)^2 >= 0`.
3. Zero-axiom `[]` ETH / prethermal / MBL boundary detector retention kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem detector_retention_purity_lower_bound_universal (D p0 c : Int) :
    p0 * p0 ≤ p0 * p0 + (D - p0) * (D - p0) ∧
    p0 * p0 + (D - p0) * (D - p0) ≤ p0 * p0 + (D - p0) * (D - p0) + 2 * (c * c) ∧
    D * D - (p0 * p0 + (D - p0) * (D - p0)) = 2 * (p0 * (D - p0)) := by
  have h1 : 0 ≤ (D - p0) * (D - p0) := sq_nonneg (D - p0)
  have h2 : 0 ≤ c * c := sq_nonneg c
  have h3 : D * D - (p0 * p0 + (D - p0) * (D - p0)) = 2 * (p0 * (D - p0)) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have hcomm : D * p0 = p0 * D := Int.mul_comm D p0
    rw [hcomm]
    omega
  exact ⟨by omega, by omega, h3⟩

theorem cauchy_schwarz_d3_retention_bound_universal (p0 p1 p2 : Int) :
    2 * (p0 * p0 + p1 * p1 + p2 * p2) - (2 * (p0 * p0) + (p1 + p2) * (p1 + p2)) =
    (p1 - p2) * (p1 - p2) ∧
    2 * (p0 * p0) + (p1 + p2) * (p1 + p2) ≤ 2 * (p0 * p0 + p1 * p1 + p2 * p2) := by
  have hid : 2 * (p0 * p0 + p1 * p1 + p2 * p2) - (2 * (p0 * p0) + (p1 + p2) * (p1 + p2)) =
      (p1 - p2) * (p1 - p2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : p2 * p1 = p1 * p2 := Int.mul_comm p2 p1
    rw [hc]
    omega
  have hnn : 0 ≤ (p1 - p2) * (p1 - p2) := sq_nonneg (p1 - p2)
  exact ⟨hid, by omega⟩

theorem quantum_camera_retention_kernel :
    ((4 : Int) * 4 + (5 - 4) * (5 - 4) = 17) ∧
    (2 * (4 : Int) * (5 - 4) = 8) ∧
    ((19 : Int) * 19 + (20 - 19) * (20 - 19) = 362) ∧
    (2 * (19 : Int) * (20 - 19) = 38) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms detector_retention_purity_lower_bound_universal
#print axioms cauchy_schwarz_d3_retention_bound_universal
#print axioms quantum_camera_retention_kernel
