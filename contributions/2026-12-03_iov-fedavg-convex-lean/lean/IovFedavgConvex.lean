/-!
# Robust IoV Federated Learning (`FedAvg`): Exact Convex-Combination Envelope (arXiv:2612.02523)
Original paper: Kasun Eranda Wijethilake, Adnan Mahmood, Yingxun Wang, Manoj Madushanka Perera, and Quan Z. Sheng,
*Fed-LgDb: Loss-guided and Distance-based Client Selection for Robust IoV Federated Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-client weighted `FedAvg` convex-envelope theorem:
   for nonnegative client selection weights `w1, w2, w3 >= 0` and benign client updates bounded in
   `[lo, hi]` (`lo <= xi <= hi`), proves cleared-denominator global-model stability:
   `lo * (w1 + w2 + w3) <= w1 * x1 + w2 * x2 + w3 * x3 <= hi * (w1 + w2 + w3)`!
2. Zero-axiom `[]` `(w = (2, 3, 5), x = (-1, 4, 2) -> -10 <= 20 <= 40)` kernel.
-/

theorem fedavg_3client_convex_envelope_universal (w1 w2 w3 x1 x2 x3 lo hi : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hw3 : 0 ≤ w3)
    (h1l : lo ≤ x1) (h1h : x1 ≤ hi)
    (h2l : lo ≤ x2) (h2h : x2 ≤ hi)
    (h3l : lo ≤ x3) (h3h : x3 ≤ hi) :
    lo * (w1 + w2 + w3) ≤ w1 * x1 + w2 * x2 + w3 * x3 ∧
    w1 * x1 + w2 * x2 + w3 * x3 ≤ hi * (w1 + w2 + w3) := by
  have a1 : 0 ≤ w1 * (x1 - lo) := Int.mul_nonneg hw1 (by omega)
  have a2 : 0 ≤ w2 * (x2 - lo) := Int.mul_nonneg hw2 (by omega)
  have a3 : 0 ≤ w3 * (x3 - lo) := Int.mul_nonneg hw3 (by omega)
  have b1 : 0 ≤ w1 * (hi - x1) := Int.mul_nonneg hw1 (by omega)
  have b2 : 0 ≤ w2 * (hi - x2) := Int.mul_nonneg hw2 (by omega)
  have b3 : 0 ≤ w3 * (hi - x3) := Int.mul_nonneg hw3 (by omega)
  simp only [Int.mul_sub] at a1 a2 a3 b1 b2 b3
  simp only [Int.mul_add]
  rw [Int.mul_comm lo w1, Int.mul_comm lo w2, Int.mul_comm lo w3,
      Int.mul_comm hi w1, Int.mul_comm hi w2, Int.mul_comm hi w3]
  exact ⟨by omega, by omega⟩

theorem iov_fedavg_convex_kernel :
    (((-1) * (2 + 3 + 5) : Int) ≤ 2 * (-1) + 3 * 4 + 5 * 2) ∧
    ((2 * (-1) + 3 * 4 + 5 * 2 : Int) ≤ 4 * (2 + 3 + 5)) :=
  ⟨by decide, by decide⟩

#print axioms fedavg_3client_convex_envelope_universal
#print axioms iov_fedavg_convex_kernel
