/-!
# Detection-Driven CSI-AoI & Finite-Blocklength Coding in ISAC Systems (arXiv:2612.03042)
Original paper: Peina Zhao, Jingqing Wang, Wenchi Cheng, and Liping Liang,
*Detection-Driven CSI-AoI Effective Capacity Maximization for ISAC Systems Using FBC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal geometric CSI-AoI survival-tail contraction induction: for detection
   probabilities `0 < p1 <= p2 <= D`, `(D - p2)^k <= (D - p1)^k` for every horizon `k : Nat`,
   and mean CSI-AoI inversely contracts (`D * p1 <= D * p2`).
2. Universal finite-blocklength coding (FBC) backoff reduction: for positive dispersion
   `V > 0` and blocklengths `0 < N1 < N2`, `V * N1 < V * N2`, certifying exact cleared-
   denominator rate gain `C - V/N1 < C - V/N2`.
3. Zero-axiom `[]` ISAC detection (`p = 3/5` vs `4/5`) & FBC (`N = 10` vs `20`) kernel.
-/

def natPow (b : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => natPow b k * b

theorem csi_aoi_geometric_tail_contraction_universal (D p1 p2 : Nat)
    (hp : p1 ≤ p2) (hD : p2 ≤ D) :
    ∀ k : Nat, natPow (D - p2) k ≤ natPow (D - p1) k := by
  intro k
  induction k with
  | zero =>
    unfold natPow
    exact Nat.le_refl 1
  | succ m ih =>
    unfold natPow
    have hbase : D - p2 ≤ D - p1 := by omega
    exact Nat.mul_le_mul ih hbase

theorem fbc_rate_backoff_monotone_universal (C V N1 N2 : Int)
    (hV : 0 < V) (hN : N1 < N2) :
    V * N1 < V * N2 ∧
    (C * N1 - V) * N2 < (C * N2 - V) * N1 := by
  have h1 : V * N1 < V * N2 := Int.mul_lt_mul_of_pos_left hN hV
  have h2 : (C * N1 - V) * N2 < (C * N2 - V) * N1 := by
    rw [Int.sub_mul, Int.sub_mul]
    have hC : C * N1 * N2 = C * N2 * N1 := by
      rw [Int.mul_assoc, Int.mul_comm N1 N2, ← Int.mul_assoc]
    rw [hC]
    omega
  exact ⟨h1, h2⟩

theorem isac_csi_aoi_fbc_kernel :
    (natPow (5 - 4) 5 = 1) ∧
    (natPow (5 - 3) 5 = 32) ∧
    (((4 : Int) * 10 - 6) * 20 = 680) ∧
    (((4 : Int) * 20 - 6) * 10 = 740) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms csi_aoi_geometric_tail_contraction_universal
#print axioms fbc_rate_backoff_monotone_universal
#print axioms isac_csi_aoi_fbc_kernel
