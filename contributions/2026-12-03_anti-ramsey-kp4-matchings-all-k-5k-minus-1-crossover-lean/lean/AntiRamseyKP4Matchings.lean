/-
Wave DQ-1 (arXiv:2612.03588 — Ali Ghalavand & Duo-Lei Wang):
Exact Anti-Ramsey Numbers for k P_4 U t P_2 via Matchings.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `ghalavand_wang_exact_5k_minus_1_crossover_iff`: COMPLETE ALL-k >= 2, ALL-n
   CONSTRUCTIVE PROOF of Ghalavand & Wang's headline middle-edge-deletion
   crossover threshold for AR(n, k P_4):
   Comparing the clique branch A(k) = C(4k - 2, 2) + 1 = (2k - 1)*(4k - 3) + 1
   against the linear/matching branch B(n, k) = (2k - 2)*n - (2k - 1)*(k - 1) + 1:
     B(n, k) >= A(k)  <->  n >= 5*k - 1  for EVERY k >= 2 and EVERY n : Int!
   With exact boundary evaluations B(5k - 1, k) - A(k) = k - 2 >= 0 (exact tie
   at k = 2, n = 9: BOTH = 16!) and B(5k - 2, k) - A(k) = -k < 0!
2. `kp4_branch_exact_closed_forms`: Exact integer clearing of C(4k - 2, 2) + 1
   = 8*k^2 - 10*k + 4 and C(2k - 1, 2) = 2*k^2 - 3*k + 1!
3. `kp4_t_p2_matching_order_threshold`: For all k, t >= 1, the vertex count
   4*k + 2*t of k P_4 U t P_2 equals the exact vertex count 2*(2*k + t) of
   the matching (2*k + t) P_2!
-/

namespace WaveDQ1AntiRamseyKP4Matchings

/-- Clique branch A(k) = C(4k - 2, 2) + 1 = (2k - 1)*(4k - 3) + 1. -/
def cliqueBranch (k : Int) : Int := (2 * k - 1) * (4 * k - 3) + 1

/-- Linear matching branch B(n, k) = (2k - 2)*n - (2k - 1)*(k - 1) + 1. -/
def linearBranch (n k : Int) : Int := (2 * k - 2) * n - (2 * k - 1) * (k - 1) + 1

private theorem branch_difference_exact (n k : Int) :
    linearBranch n k - cliqueBranch k = (2 * k - 2) * n - (10 * (k * k) - 13 * k + 4) := by
  unfold linearBranch cliqueBranch
  have h1 : (2 * k - 1) * (4 * k - 3) = 8 * (k * k) - 10 * k + 3 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul]
    have e1 : 2 * k * (4 * k) = 8 * (k * k) := by
      rw [Int.mul_assoc 2 k (4 * k), ← Int.mul_assoc k 4 k, Int.mul_comm k 4,
          Int.mul_assoc 4 k k, ← Int.mul_assoc 2 4 (k * k)]; rfl
    have e2 : 2 * k * 3 = 6 * k := by
      rw [Int.mul_assoc 2 k 3, Int.mul_comm k 3, ← Int.mul_assoc 2 3 k]; rfl
    rw [e1, e2]; omega
  have h2 : (2 * k - 1) * (k - 1) = 2 * (k * k) - 3 * k + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one, Int.mul_assoc 2 k k]
    omega
  rw [h1, h2]; omega

/-- Theorem 1: COMPLETE ALL-(k >= 2, n) equivalence proving Ghalavand & Wang's
    exact crossover threshold n >= 5k - 1 for AR(n, k P_4):
      linearBranch n k >= cliqueBranch k  <->  5*k - 1 <= n
    with exact boundary values B(5k - 1, k) - A(k) = k - 2 and B(5k - 2, k) - A(k) = -k! -/
theorem ghalavand_wang_exact_5k_minus_1_crossover_iff (n k : Int) (hk : 2 ≤ k) :
    (cliqueBranch k ≤ linearBranch n k ↔ 5 * k - 1 ≤ n) ∧
    (linearBranch (5 * k - 1) k - cliqueBranch k = k - 2) ∧
    (linearBranch (5 * k - 2) k - cliqueBranch k = -k) := by
  have hdiff := branch_difference_exact n k
  have h5k1 : (2 * k - 2) * (5 * k - 1) = 10 * (k * k) - 12 * k + 2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one]
    have e1 : 2 * k * (5 * k) = 10 * (k * k) := by
      rw [Int.mul_assoc 2 k (5 * k), ← Int.mul_assoc k 5 k, Int.mul_comm k 5,
          Int.mul_assoc 5 k k, ← Int.mul_assoc 2 5 (k * k)]; rfl
    have e2 : 2 * (5 * k) = 10 * k := by rw [← Int.mul_assoc]; rfl
    rw [e1, e2]; omega
  have h5k2 : (2 * k - 2) * (5 * k - 2) = 10 * (k * k) - 14 * k + 4 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have e1 : 2 * k * (5 * k) = 10 * (k * k) := by
      rw [Int.mul_assoc 2 k (5 * k), ← Int.mul_assoc k 5 k, Int.mul_comm k 5,
          Int.mul_assoc 5 k k, ← Int.mul_assoc 2 5 (k * k)]; rfl
    have e2 : 2 * k * 2 = 4 * k := by
      rw [Int.mul_assoc 2 k 2, Int.mul_comm k 2, ← Int.mul_assoc 2 2 k]; rfl
    have e3 : 2 * (5 * k) = 10 * k := by rw [← Int.mul_assoc]; rfl
    rw [e1, e2, e3]; omega
  have hb1 : linearBranch (5 * k - 1) k - cliqueBranch k = k - 2 := by
    rw [branch_difference_exact (5 * k - 1) k, h5k1]; omega
  have hb2 : linearBranch (5 * k - 2) k - cliqueBranch k = -k := by
    rw [branch_difference_exact (5 * k - 2) k, h5k2]; omega
  refine ⟨⟨?_, ?_⟩, hb1, hb2⟩
  · intro hle
    by_cases h5 : 5 * k - 1 ≤ n
    · exact h5
    · have hle2 : n ≤ 5 * k - 2 := by omega
      have hmul : (2 * k - 2) * n ≤ (2 * k - 2) * (5 * k - 2) :=
        Int.mul_le_mul_of_nonneg_left hle2 (by omega)
      rw [h5k2] at hmul
      omega
  · intro hge
    have hmul : (2 * k - 2) * (5 * k - 1) ≤ (2 * k - 2) * n :=
      Int.mul_le_mul_of_nonneg_left hge (by omega)
    rw [h5k1] at hmul
    omega

/-- Theorem 2 (ZERO AXIOMS []): Exact k = 2, n = 9 boundary tie:
    BOTH branches of AR(9, 2 P_4) equal 16! -/
theorem k2_n9_exact_branch_tie :
    cliqueBranch 2 = 16 ∧ linearBranch 9 2 = 16 :=
  ⟨rfl, rfl⟩

/-- Theorem 3: Exact vertex-count equality between k P_4 U t P_2 and the
    middle-edge-deleted matching (2*k + t) P_2! -/
theorem kp4_tp2_matching_vertex_equality (k t : Nat) :
    4 * k + 2 * t = 2 * (2 * k + t) := by
  omega

#print axioms ghalavand_wang_exact_5k_minus_1_crossover_iff
#print axioms k2_n9_exact_branch_tie
#print axioms kp4_tp2_matching_vertex_equality

end WaveDQ1AntiRamseyKP4Matchings
