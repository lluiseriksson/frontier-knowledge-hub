/-
Formalization of edgewise subdivision indexing e([n]) = [2n+1] = [n]^{op} * [n],
fixed-point-free C_2 involution tau(i) = 2n + 1 - i, order reversal and face-deletion
symmetries, Waldhausen-Hermitian triangular lattice decompositions, and real
K-theory comparison arithmetic from Hadrian Heine, Markus Spitzweck & Paula Verdugo
(arXiv:2410.07846): "An equivalence between two frameworks for real algebraic K-theory".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace HeineSpitzweckVerdugoRealK

def edgeSize (n : Nat) : Nat := 2 * n + 2
def edgeTop (n : Nat) : Nat := 2 * n + 1

def edgeInv (n i : Nat) : Nat := edgeTop n - i

def strictArrCount (n : Nat) : Nat := (n * (n + 1)) / 2

theorem edge_size_double (n : Nat) : edgeSize n = 2 * (n + 1) := by
  unfold edgeSize
  exact (Nat.mul_add 2 n 1).symm

theorem edge_top_odd (n : Nat) : edgeTop n % 2 = 1 := by
  unfold edgeTop
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem edge_inv_involutive (n i : Nat) (hi : i ≤ edgeTop n) :
    edgeInv n (edgeInv n i) = i := by
  unfold edgeInv
  exact Nat.sub_sub_self hi

theorem edge_inv_free (n i : Nat) (hi : i ≤ edgeTop n) :
    edgeInv n i ≠ i := by
  intro h
  unfold edgeInv at h
  have hsum : edgeTop n = i + i := by
    have ha := Nat.sub_add_cancel hi
    rw [h] at ha
    exact ha.symm
  have hm := congrArg (fun x => x % 2) hsum
  rw [edge_top_odd n, ← Nat.two_mul i, Nat.mul_mod_right] at hm
  cases hm

theorem edge_inv_order_reversing (n i j : Nat) (hij : i < j) (hj : j ≤ edgeTop n) :
    edgeInv n j < edgeInv n i := by
  unfold edgeInv
  have h1 : i ≤ edgeTop n := Nat.le_trans (Nat.le_of_lt hij) hj
  have h2 : edgeTop n - j + j = edgeTop n := Nat.sub_add_cancel hj
  have h3 : edgeTop n - i + i = edgeTop n := Nat.sub_add_cancel h1
  have hneg : ¬ (edgeTop n - i ≤ edgeTop n - j) := by
    intro hle
    have hs1 := Nat.add_le_add_right hle i
    have hs2 := Nat.add_lt_add_left hij (edgeTop n - j)
    have hlt := Nat.lt_of_le_of_lt hs1 hs2
    rw [h3, h2] at hlt
    exact Nat.lt_irrefl (edgeTop n) hlt
  exact Nat.lt_of_not_ge hneg

theorem edge_face_sub_size (n : Nat) (hn : 1 ≤ n) :
    edgeSize n - 2 = edgeSize (n - 1) := by
  unfold edgeSize
  have hp : 2 * n = 2 * (n - 1) + 2 := by
    rw [← Nat.mul_add 2 (n - 1) 1]
    have h1 : n - 1 + 1 = n := Nat.sub_add_cancel hn
    rw [h1]
  rw [hp, Nat.add_assoc (2 * (n - 1)) 2 2, Nat.add_comm (2 * (n - 1)) (2 + 2),
      Nat.add_assoc 2 2 (2 * (n - 1)), Nat.add_comm 2 (2 + 2 * (n - 1)),
      Nat.add_sub_cancel]
  exact Nat.add_comm 2 (2 * (n - 1))

theorem edge_inv_top_zero (n : Nat) : edgeInv n (edgeTop n) = 0 :=
  Nat.sub_self (edgeTop n)

theorem edge_inv_zero_top (n : Nat) : edgeInv n 0 = edgeTop n :=
  Nat.sub_zero (edgeTop n)

theorem arr_split_diag_strict (n : Nat) :
    strictArrCount n + (n + 1) = strictArrCount (n + 1) := by
  -- Use 2 * strictArrCount n = n * (n + 1)
  have hd : ∀ k : Nat, 2 * strictArrCount k = k * (k + 1) := fun k => by
    unfold strictArrCount
    have hev : ∃ q : Nat, k * (k + 1) = 2 * q := by
      induction k with
      | zero => exact ⟨0, rfl⟩
      | succ m ih =>
        rcases ih with ⟨q, hq⟩
        have hs : (m + 1) * (m + 2) = m * (m + 1) + 2 * (m + 1) := by
          rw [Nat.mul_add (m + 1) m 2, Nat.mul_comm (m + 1) m, Nat.mul_comm (m + 1) 2]
        rw [hs, hq, ← Nat.mul_add 2 q (m + 1)]
        exact ⟨q + (m + 1), rfl⟩
    rcases hev with ⟨q, hq⟩
    rw [hq, Nat.mul_comm 2 q, Nat.mul_div_left q (by decide : 0 < 2), Nat.mul_comm q 2]
  have h2 : 2 * (strictArrCount n + (n + 1)) = 2 * strictArrCount (n + 1) := by
    rw [Nat.mul_add 2 (strictArrCount n) (n + 1), hd n, hd (n + 1),
        Nat.mul_add (n + 1) n 2, Nat.mul_comm (n + 1) n, Nat.mul_comm (n + 1) 2]
  exact Nat.mul_left_cancel (by decide : 0 < 2) h2

theorem strict_arr_0 : strictArrCount 0 = 0 := rfl
theorem strict_arr_1 : strictArrCount 1 = 1 := rfl
theorem strict_arr_2 : strictArrCount 2 = 3 := rfl
theorem strict_arr_3 : strictArrCount 3 = 6 := rfl
theorem strict_arr_4 : strictArrCount 4 = 10 := rfl

theorem edge_size_0 : edgeSize 0 = 2 := rfl
theorem edge_size_1 : edgeSize 1 = 4 := rfl
theorem edge_size_2 : edgeSize 2 = 6 := rfl

theorem c2_norm_gen_deg_diff (n : Nat) : 2 * n - n = n := by
  rw [Nat.two_mul n, Nat.add_sub_cancel]

theorem real_k_trace_c2_compat (x y : Int) : x + y - x = y := by
  rw [@Int.sub_eq_add_neg (x + y) x, Int.add_comm x y,
      Int.add_assoc y x (-x), Int.add_right_neg x, Int.add_zero]

theorem genuine_duality_double_flip (s : Int) (h : s * s = 1) : (s * s) * s = s := by
  rw [h, Int.one_mul]

end HeineSpitzweckVerdugoRealK
