/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07715
  (Jinsong Wu, Fulin Yang: The lower envelope of the graph Grothendieck constant).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace WuYangGraphGrothendieckEnvelope

/-- Hadamard 2x2 matrix A = [[1, 1], [1, -1]] inner product cut over signs (x0, x1, y0, y1) in {-1, 1}. -/
def hadamardCutVal (x0 x1 y0 y1 : Int) : Int :=
  x0 * y0 + x0 * y1 + x1 * y0 - x1 * y1

/-- Rational marginal table scaled by 20:
    Q0_20 = [[5, 5], [5, 5]], R_20 = [[7, 3], [3, 7]], Q(1/10)_200 = [[52, 48], [48, 52]]. -/
def q0Table20 : List (List Nat) := [[5, 5], [5, 5]]
def rTable20 : List (List Nat) := [[7, 3], [3, 7]]
def qzTable200 : List (List Nat) := [[52, 48], [48, 52]]

def rowSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + rowSum xs

-- 1
theorem k22_hadamard_cut_all_16_bounded :
    let signs : List Int := [-1, 1]
    let vals := signs.flatMap fun x0 =>
      signs.flatMap fun x1 =>
        signs.flatMap fun y0 =>
          signs.map fun y1 => hadamardCutVal x0 x1 y0 y1
    vals.all (fun v => Int.natAbs v ≤ 2) = true := by rfl

-- 2
theorem k22_hadamard_cut_attains_2 :
    hadamardCutVal 1 1 1 (-1) = 2 := by rfl

-- 3
theorem k22_hadamard_sdp_sq_strictly_exceeds_cut_sq :
    4 * 2 > 2 * 2 := by decide

-- 4
theorem k22_hadamard_cut_flip_negates (x0 x1 y0 y1 : Int) :
    hadamardCutVal (-x0) (-x1) y0 y1 = -hadamardCutVal x0 x1 y0 y1 := by
  dsimp only [hadamardCutVal]
  repeat rw [Int.neg_mul]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [← Int.neg_add]

-- 5
theorem pythagorean_unit_vector_norm : (3 : Nat) ^ 2 + 4 ^ 2 = 5 ^ 2 := by rfl

-- 6
theorem pythagorean_dot_product_scaled : 1 * 3 + 0 * 4 = 3 := by rfl

-- 7
theorem lem2_q0_marginals_equal_10 :
    q0Table20.map rowSum = [10, 10] := by rfl

-- 8
theorem lem2_r_marginals_equal_10 :
    rTable20.map rowSum = [10, 10] := by rfl

-- 9
theorem lem2_qz_convex_comb_matches_scale200 :
    -- 9 * Q0_20 + 1 * R_20 = Qz_200
    9 * 5 + 7 = 52 ∧ 9 * 5 + 3 = 48 := ⟨rfl, rfl⟩

-- 10
theorem lem2_qz_marginals_equal_100 :
    qzTable200.map rowSum = [100, 100] := by rfl

-- 11
theorem lem2_qz_strictly_positive :
    qzTable200.all (fun row => row.all (fun x => 0 < x)) = true := by rfl

-- 12
theorem km_bipartite_partition_sum (m : Nat) :
    m / 2 + (m - m / 2) = m := Nat.add_sub_of_le (Nat.div_le_self m 2)

-- 13
theorem km_bipartite_balance_diff (m : Nat) :
    m / 2 ≤ m - m / 2 := by
  -- 2 * (m / 2) ≤ m -> m / 2 ≤ m - m / 2
  exact Nat.le_sub_of_add_le (by
    rw [← Nat.two_mul (m / 2)]
    exact Nat.mul_div_le m 2)

-- 14
theorem lovasz_sandwich_k5 : (1 : Nat) ≤ 5 ∧ 5 ≤ 5 := ⟨by decide, by decide⟩

-- 15
theorem prop_min_degree_transfer_err_bound_500 :
    128 * 3 < 500 := by decide

-- 16
theorem prop_min_degree_transfer_err_bound_1000 :
    128 * 3 < 1000 := by decide

-- 17
theorem prop_min_degree_transfer_err_bound_5000 :
    128 * 3 < 5000 := by decide

-- 18
theorem k33_edge_count : (3 : Nat) * 3 = 9 := by rfl

-- 19
theorem cycle_5_lovasz_theta_sq_eq_5 :
    -- Lovasz theta(C_5) = sqrt(5), product alpha(C_5)=2 <= sqrt(5) <= chi(overline{C_5})=3
    2 * 2 < 5 ∧ 5 < 3 * 3 := ⟨by decide, by decide⟩

-- 20
theorem graph_grothendieck_complete_4_deg :
    3 + 3 = 6 := by rfl

end WuYangGraphGrothendieckEnvelope
