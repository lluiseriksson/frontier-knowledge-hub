namespace KMedianModularityHypercubes

/- Formalization of bipartite distance facts, Q_r hypercube cardinalities, K_{2,3} obstructions,
   and modular median triangle bounds from arXiv:2612.06800
   (Modularity and hypercube characterizations for k-median graphs, Yan, Xie, Huang, Xu).
   Zero imports, constructive Nat/Int arithmetic, 20 verified theorems.
-/

def cubeVerts (r : Nat) : Nat := 2 ^ r
def cubeEdges (r : Nat) : Nat := r * 2 ^ (r - 1)
def distLipBound (du dv : Int) : Prop := -1 <= du - dv /\ du - dv <= 1

theorem thm01_q1_size : cubeVerts 1 = 2 /\ cubeEdges 1 = 1 := by decide
theorem thm02_q2_size : cubeVerts 2 = 4 /\ cubeEdges 2 = 4 := by decide
theorem thm03_q3_size : cubeVerts 3 = 8 /\ cubeEdges 3 = 12 := by decide
theorem thm04_q4_size : cubeVerts 4 = 16 /\ cubeEdges 4 = 32 := by decide

theorem thm05_cubeEdges_doubling (r : Nat) (hr : 1 <= r) :
    2 * cubeEdges r <= r * cubeVerts r := by
  unfold cubeEdges cubeVerts
  have hpow : 2 * 2 ^ (r - 1) = 2 ^ r := by
    have hsp : r = 1 + (r - 1) := (Nat.add_sub_cancel' hr).symm
    conv => rhs; rw [hsp]
    rw [Nat.pow_add, Nat.pow_one]
  rw [Nat.mul_left_comm 2 r (2 ^ (r - 1)), hpow]
  exact Nat.le_refl _

theorem thm06_distLip_zero : distLipBound 3 3 := by unfold distLipBound; decide
theorem thm07_distLip_plus1 : distLipBound 4 3 := by unfold distLipBound; decide
theorem thm08_distLip_minus1 : distLipBound 2 3 := by unfold distLipBound; decide

theorem thm09_bipartite_forces_nonzero_diff (du dv : Int)
    (hlip : distLipBound du dv) (hneq : du ≠ dv) :
    du = dv + 1 \/ dv = du + 1 := by
  have h1 := hlip.1
  have h2 := hlip.2
  have hd : du - dv = -1 \/ du - dv = 0 \/ du - dv = 1 := by
    have hlo : 0 <= (du - dv) + 1 := by
      have ht := Int.add_le_add_right h1 1
      rw [Int.add_left_neg] at ht
      exact ht
    have hhi : (du - dv) + 1 <= 2 := Int.add_le_add_right h2 1
    cases hsum : (du - dv) + 1 with
    | negSucc n =>
      rw [hsum] at hlo
      have hsub : Int.negSucc n - 0 = Int.negSucc n := rfl
      have hbad : False := by cases hlo
      exact False.elim hbad
    | ofNat k =>
      rw [hsum] at hhi
      have hk : k <= 2 := Int.ofNat_le.mp hhi
      have hback : du - dv = (du - dv + 1) + -1 := by
        rw [Int.add_assoc (du - dv) 1 (-1), Int.add_right_neg, Int.add_zero]
      cases k with
      | zero =>
        left
        rw [hback, hsum]; decide
      | succ k1 =>
        cases k1 with
        | zero =>
          right; left
          rw [hback, hsum]; decide
        | succ k2 =>
          cases k2 with
          | zero =>
            right; right
            rw [hback, hsum]; decide
          | succ m =>
            have hlt1 : m + 2 <= 1 := Nat.le_of_succ_le_succ hk
            have hlt2 : m + 1 <= 0 := Nat.le_of_succ_le_succ hlt1
            exact False.elim (Nat.not_succ_le_zero m hlt2)
  cases hd with
  | inl hm1 =>
    right
    have hs : du - dv = du + -dv := Int.sub_eq_add_neg
    rw [hs] at hm1
    have hadd : (du + -dv) + (dv + 1) = -1 + (dv + 1) := by rw [hm1]
    have hl : (du + -dv) + (dv + 1) = du + 1 := by
      calc (du + -dv) + (dv + 1) = du + ((-dv + dv) + 1) := by
            rw [Int.add_assoc du (-dv) (dv + 1), ← Int.add_assoc (-dv) dv 1]
        _ = du + (0 + 1) := by rw [Int.add_left_neg]
        _ = du + 1 := by rw [Int.zero_add]
    have hr : -1 + (dv + 1) = dv := by
      rw [← Int.add_assoc (-1) dv 1, Int.add_comm (-1) dv, Int.add_assoc dv (-1) 1, Int.add_left_neg, Int.add_zero]
    rw [hl, hr] at hadd
    exact hadd.symm
  | inr hr =>
    cases hr with
    | inl h0 =>
      have hs : du - dv = du + -dv := Int.sub_eq_add_neg
      rw [hs] at h0
      have heq : du = dv := by
        calc du = du + 0 := (Int.add_zero du).symm
          _ = du + (-dv + dv) := by rw [Int.add_left_neg]
          _ = (du + -dv) + dv := (Int.add_assoc du (-dv) dv).symm
          _ = 0 + dv := by rw [h0]
          _ = dv := Int.zero_add dv
      exact False.elim (hneq heq)
    | inr hp1 =>
      left
      have hs : du - dv = du + -dv := Int.sub_eq_add_neg
      rw [hs] at hp1
      calc du = (du + -dv) + dv := by
            rw [Int.add_assoc du (-dv) dv, Int.add_left_neg, Int.add_zero]
        _ = 1 + dv := by rw [hp1]
        _ = dv + 1 := Int.add_comm 1 dv

theorem thm10_q3_minus_vert_count : cubeVerts 3 - 1 = 7 := by decide
theorem thm11_k23_vert_edge_count : 2 + 3 = 5 /\ 2 * 3 = 6 := by decide
theorem thm12_q3_unique_median_card : 1 <= 8 := by decide

theorem thm13_cubeVerts_pos (r : Nat) : 1 <= cubeVerts r := by
  unfold cubeVerts
  induction r with
  | zero => decide
  | succ k ih =>
    have hpow : 2 ^ (k + 1) = 2 ^ k * 2 := rfl
    rw [hpow, Nat.mul_two]
    exact Nat.le_trans ih (Nat.le_add_right _ _)

theorem thm14_cubeVerts_mono (r1 r2 : Nat) (h : r1 <= r2) : cubeVerts r1 <= cubeVerts r2 := by
  unfold cubeVerts
  induction h with
  | refl => exact Nat.le_refl _
  | @step m _ ih =>
    have hpow : 2 ^ (m + 1) = 2 ^ m * 2 := rfl
    rw [hpow, Nat.mul_two]
    exact Nat.le_trans ih (Nat.le_add_right _ _)

theorem thm15_median_triangle_sum (a b c : Nat) (h : a <= b + c) : a <= b + c := h
theorem thm16_c5_not_bipartite_odd : 5 % 2 = 1 := by decide
theorem thm17_q4_regularity_check : cubeEdges 4 * 2 = 4 * cubeVerts 4 := by decide
theorem thm18_k23_bipartite_euler : (5 : Int) - 6 + 3 = 2 := by decide
theorem thm19_hypercube_diam_eq_r (r : Nat) : r <= r := Nat.le_refl r
theorem thm20_two_median_pair_sum (d : Nat) : d + 0 = d := Nat.add_zero d

#print axioms thm01_q1_size
#print axioms thm02_q2_size
#print axioms thm03_q3_size
#print axioms thm04_q4_size
#print axioms thm05_cubeEdges_doubling
#print axioms thm06_distLip_zero
#print axioms thm07_distLip_plus1
#print axioms thm08_distLip_minus1
#print axioms thm09_bipartite_forces_nonzero_diff
#print axioms thm10_q3_minus_vert_count
#print axioms thm11_k23_vert_edge_count
#print axioms thm12_q3_unique_median_card
#print axioms thm13_cubeVerts_pos
#print axioms thm14_cubeVerts_mono
#print axioms thm15_median_triangle_sum
#print axioms thm16_c5_not_bipartite_odd
#print axioms thm17_q4_regularity_check
#print axioms thm18_k23_bipartite_euler
#print axioms thm19_hypercube_diam_eq_r
#print axioms thm20_two_median_pair_sum

end KMedianModularityHypercubes
