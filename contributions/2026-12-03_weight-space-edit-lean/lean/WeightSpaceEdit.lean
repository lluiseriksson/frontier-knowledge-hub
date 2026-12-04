/-!
# Weight-Space Programming Sparse Edit Perturbation Bound (arXiv:2612.02470)
Original paper: Daanish Qureshi, Aakash Patel, Syed Asad Rizvi, David van Dijk,
*Initial Controlled Studies of Weight Space Programming in Biological Foundation Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-entry sparse weight-edit L1-L_inf Holder perturbation bound proving `|d1*x1 + d2*x2 + d3*x3| <= 3 * eps * M` when `|di| <= eps` and `|xi| <= M`:
2. Zero-axiom `[]` sparse weight-edit kernel.
-/

private theorem mul_abs_bound (d x eps m : Int)
    (hd : -eps ≤ d ∧ d ≤ eps) (hx : -m ≤ x ∧ x ≤ m) (_he : 0 ≤ eps) (_hm : 0 ≤ m) :
    -(eps * m) ≤ d * x ∧ d * x ≤ eps * m := by
  have a1 : 0 ≤ (eps - d) * (m - x) := Int.mul_nonneg (by omega) (by omega)
  have a2 : 0 ≤ (eps + d) * (m + x) := Int.mul_nonneg (by omega) (by omega)
  have b1 : 0 ≤ (eps - d) * (m + x) := Int.mul_nonneg (by omega) (by omega)
  have b2 : 0 ≤ (eps + d) * (m - x) := Int.mul_nonneg (by omega) (by omega)
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub] at a1
  rw [Int.add_mul, Int.mul_add, Int.mul_add] at a2
  rw [Int.sub_mul, Int.mul_add, Int.mul_add] at b1
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub] at b2
  exact ⟨by omega, by omega⟩

theorem weight_edit_sparse_perturbation_bound
    (d1 d2 d3 x1 x2 x3 eps m : Int) (_he : 0 ≤ eps) (_hm : 0 ≤ m)
    (hd1 : -eps ≤ d1 ∧ d1 ≤ eps) (hd2 : -eps ≤ d2 ∧ d2 ≤ eps) (hd3 : -eps ≤ d3 ∧ d3 ≤ eps)
    (hx1 : -m ≤ x1 ∧ x1 ≤ m) (hx2 : -m ≤ x2 ∧ x2 ≤ m) (hx3 : -m ≤ x3 ∧ x3 ≤ m) :
    -(3 * (eps * m)) ≤ d1 * x1 + d2 * x2 + d3 * x3 ∧
    d1 * x1 + d2 * x2 + d3 * x3 ≤ 3 * (eps * m) := by
  have p1 := mul_abs_bound d1 x1 eps m hd1 hx1 _he _hm
  have p2 := mul_abs_bound d2 x2 eps m hd2 hx2 _he _hm
  have p3 := mul_abs_bound d3 x3 eps m hd3 hx3 _he _hm
  exact ⟨by omega, by omega⟩

theorem weight_edit_kernel : (-(3 * (5 * 10)) : Int) ≤ 5 * 8 + (-3) * (-10) + 4 * 7 := by
  decide

#print axioms weight_edit_sparse_perturbation_bound
#print axioms weight_edit_kernel
