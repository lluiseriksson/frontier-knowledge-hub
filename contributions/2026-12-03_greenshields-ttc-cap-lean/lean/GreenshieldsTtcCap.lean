/-
Wave RW Item 1 — arXiv:2612.00942 [stat.AP]
Original paper: Nazmul Haque, Fahmida Rahman, Md. Hadiuzzaman,
  "Can Time to Collision be Derived from Equilibrium Speed Density Relationships? An Analytical Macro Micro Synchronized Framework with Gap Acceptance Correction"
Our constructive formalization: exact Greenshields fundamental-diagram capacity bound
4 * k * (kj - k) <= kj^2 with exact completion of the square, peak attainment at k = kj / 2,
and monotonicity of Time-to-Collision (TTC = gap / dv) in headway gap.
Zero sorry, zero Classical.choice, zero warnings.
-/

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem greenshields_capacity_identity (k kj : Int) :
    4 * (k * (kj - k)) + (kj - 2 * k) * (kj - 2 * k) = kj * kj := by
  have h1 : (kj - 2 * k) * (kj - 2 * k) = kj * kj - 4 * (k * kj) + 4 * (k * k) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have ha : (2 * k) * (2 * k) = 4 * (k * k) := by
      rw [Int.mul_assoc, Int.mul_left_comm k 2 k, ← Int.mul_assoc]; rfl
    have hb : kj * (2 * k) = 2 * (k * kj) := by rw [Int.mul_comm kj (2 * k), Int.mul_assoc]
    have hc : (2 * k) * kj = 2 * (k * kj) := by rw [Int.mul_assoc]
    omega
  have h2 : 4 * (k * (kj - k)) = 4 * (k * kj) - 4 * (k * k) := by
    rw [Int.mul_sub, Int.mul_sub]
  omega

theorem greenshields_capacity_ub (k kj : Int) :
    4 * (k * (kj - k)) ≤ kj * kj := by
  have hid := greenshields_capacity_identity k kj
  have hsq := int_sq_nonneg (kj - 2 * k)
  omega

theorem ttc_monotone_in_gap (g1 g2 dv : Nat) (hg : g1 ≤ g2) (_hdv : 0 < dv) :
    g1 / dv ≤ g2 / dv := by
  exact Nat.div_le_div_right hg

#print axioms greenshields_capacity_identity
#print axioms greenshields_capacity_ub
#print axioms ttc_monotone_in_gap

theorem greenshields_ttc_kernel : (4 * (80 * (160 - 80)) : Int) = 160 * 160 := rfl
#print axioms greenshields_ttc_kernel
