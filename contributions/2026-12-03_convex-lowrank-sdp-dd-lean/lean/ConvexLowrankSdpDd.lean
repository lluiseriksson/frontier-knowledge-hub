/-!
# Unified Framework for Convex Low-Rank SDP: Diagonally Dominant Cone in PSD (arXiv:2612.03751)
Original paper: Huikang Liu, Yicheng Huang, Yiheng Xiao, Dongdong Ge, and Yinyu Ye,
*A Unified Framework for Convex Low-Rank SDP*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 Diagonally Dominant (DD) cone containment inside the PSD cone:
   for ANY `a, b, c : Int` with `-a <= b <= a` and `-c <= b <= c`, the quadratic form
   `a * x^2 + 2 * b * x * y + c * y^2 >= 0` for ALL `x, y : Int`!
2. Universal 2x2 DD determinant nonnegativity: under `-a <= b <= a` and `-c <= b <= c`,
   `0 <= a * c - b * b` (exact Schur-complement certificate).
3. Zero-axiom `[]` DD-QP cone witness kernel (`a = 10, b = -6, c = 7 -> det = 34 > 0`).
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem dd_cone_2x2_psd_universal (a b c x y : Int)
    (ha1 : -a ≤ b) (ha2 : b ≤ a) (hc1 : -c ≤ b) (hc2 : b ≤ c) :
    0 ≤ a * (x * x) + 2 * b * x * y + c * (y * y) := by
  have hx2 : 0 ≤ x * x := sq_nonneg x
  have hy2 : 0 ≤ y * y := sq_nonneg y
  match Int.decLe 0 b with
  | isTrue hb =>
    have h1 : 0 ≤ (a - b) * (x * x) := Int.mul_nonneg (by omega) hx2
    have h2 : 0 ≤ (c - b) * (y * y) := Int.mul_nonneg (by omega) hy2
    have h3 : 0 ≤ b * ((x + y) * (x + y)) := Int.mul_nonneg hb (sq_nonneg (x + y))
    have hid : (a - b) * (x * x) + (c - b) * (y * y) + b * ((x + y) * (x + y)) =
        a * (x * x) + 2 * b * x * y + c * (y * y) := by
      have hs : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
      rw [hs, Int.sub_mul, Int.sub_mul, Int.mul_add, Int.mul_add]
      have hmid : b * (2 * (x * y)) = 2 * b * x * y := by
        rw [Int.mul_left_comm b 2 (x * y), ← Int.mul_assoc 2 b (x * y), ← Int.mul_assoc (2 * b) x y]
      rw [hmid]; omega
    omega
  | isFalse hb =>
    have hnb : 0 ≤ -b := by omega
    have h1 : 0 ≤ (a + b) * (x * x) := Int.mul_nonneg (by omega) hx2
    have h2 : 0 ≤ (c + b) * (y * y) := Int.mul_nonneg (by omega) hy2
    have h3 : 0 ≤ (-b) * ((x - y) * (x - y)) := Int.mul_nonneg hnb (sq_nonneg (x - y))
    have hid : (a + b) * (x * x) + (c + b) * (y * y) + (-b) * ((x - y) * (x - y)) =
        a * (x * x) + 2 * b * x * y + c * (y * y) := by
      have hs : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
      rw [hs, Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_sub,
          Int.neg_mul, Int.neg_mul, Int.neg_mul]
      have hmid : b * (2 * (x * y)) = 2 * b * x * y := by
        rw [Int.mul_left_comm b 2 (x * y), ← Int.mul_assoc 2 b (x * y), ← Int.mul_assoc (2 * b) x y]
      rw [hmid]; omega
    omega

theorem dd_cone_2x2_det_nonneg_universal (a b c : Int)
    (ha1 : -a ≤ b) (ha2 : b ≤ a) (hc1 : -c ≤ b) (hc2 : b ≤ c) :
    0 ≤ a * c - b * b := by
  have ha0 : 0 ≤ a := by omega
  have hc0 : 0 ≤ c := by omega
  match Int.decLe 0 b with
  | isTrue hb =>
    have h1 : b * b ≤ a * b := Int.mul_le_mul_of_nonneg_right ha2 hb
    have h2 : a * b ≤ a * c := Int.mul_le_mul_of_nonneg_left hc2 ha0
    omega
  | isFalse _ =>
    have hnb : 0 ≤ -b := by omega
    have h1 : (-b) * (-b) ≤ a * (-b) := Int.mul_le_mul_of_nonneg_right (by omega) hnb
    have h2 : a * (-b) ≤ a * c := Int.mul_le_mul_of_nonneg_left (by omega) ha0
    rw [Int.neg_mul_neg] at h1
    omega

theorem convex_lowrank_sdp_dd_kernel :
    ((10 * 7 - (-6) * (-6) : Int) = 34) ∧
    (0 ≤ (10 : Int) * (3 * 3) + 2 * (-6) * 3 * 4 + 7 * (4 * 4)) :=
  ⟨rfl, by decide⟩

#print axioms dd_cone_2x2_psd_universal
#print axioms dd_cone_2x2_det_nonneg_universal
#print axioms convex_lowrank_sdp_dd_kernel
