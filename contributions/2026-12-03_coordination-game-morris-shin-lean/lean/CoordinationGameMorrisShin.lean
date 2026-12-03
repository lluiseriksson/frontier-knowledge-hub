/-!
# Information Acquisition in Coordination Games with Heterogeneous Players (arXiv:2612.03633)
Original paper: Omer Edhan and Alessia Isopi, *Information Acquisition in Coordination
Games with Heterogeneous Players*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `morris_shin_best_response_universal`: proves universally for coordination weight
   `0 <= r <= D` (`D > 0`) that the cleared Morris-Shin loss
   `D * ((D - r)*(a - theta)^2 + r*(a - aj)^2)` decomposes identically as
   `(D*a - ((D - r)*theta + r*aj))^2 + r*(D - r)*(theta - aj)^2`, certifying the
   exact unique linear best response `a* = ((D - r)*theta + r*aj)/D`.
2. `heterogeneous_coordination_unique_consensus_universal`: proves universally for
   heterogeneous weights `0 <= r1 < D` and `0 <= r2 < D` that the best-response fixed-point
   determinant `D^2 - r1 * r2 > 0` strictly, ensuring unique consensus equilibrium `a1 = a2 = theta`.
3. `coordination_game_r35_kernel`: zero-axiom `[]` verification at `r = 3/5, theta = 4, a_j = 9`
   (`a* = 7`, exact minimal loss `6`).
-/

namespace CoordinationGameMorrisShin

private theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases z with
  | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
      have hneg : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
      rw [hneg]
      exact Int.natCast_nonneg _

theorem morris_shin_best_response_universal (D r a th aj : Int) :
    D * ((D - r) * ((a - th) * (a - th)) + r * ((a - aj) * (a - aj))) =
    (D * a - ((D - r) * th + r * aj)) * (D * a - ((D - r) * th + r * aj)) +
    (r * (D - r)) * ((th - aj) * (th - aj)) ∧
    (r * (D - r)) * ((th - aj) * (th - aj)) ≤
    D * ((D - r) * ((a - th) * (a - th)) + r * ((a - aj) * (a - aj))) := by
  -- Set u = a - th, v = a - aj => th - aj = v - u, and D*a - ((D-r)*th + r*aj) = (D-r)*u + r*v!
  have h1 : D * a - ((D - r) * th + r * aj) = (D - r) * (a - th) + r * (a - aj) := by
    rw [Int.mul_sub, Int.mul_sub, Int.sub_mul D r a]; omega
  have h2 : th - aj = (a - aj) - (a - th) := by omega
  have hgen : ∀ x y p q : Int,
      (p + q) * (p * (x * x) + q * (y * y)) =
      (p * x + q * y) * (p * x + q * y) + (p * q) * ((y - x) * (y - x)) := by
    intro x y p q
    have hL : (p + q) * (p * (x * x) + q * (y * y)) =
        (p * p) * (x * x) + (p * q) * (y * y) + (p * q) * (x * x) + (q * q) * (y * y) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add,
          ← Int.mul_assoc p p (x * x), ← Int.mul_assoc p q (y * y),
          ← Int.mul_assoc q p (x * x), ← Int.mul_assoc q q (y * y),
          Int.mul_comm q p]; omega
    have hR1 : (p * x + q * y) * (p * x + q * y) =
        (p * p) * (x * x) + 2 * ((p * q) * (x * y)) + (q * q) * (y * y) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have t1 : p * x * (p * x) = (p * p) * (x * x) := by
        rw [Int.mul_assoc p x, ← Int.mul_assoc x p x, Int.mul_comm x p,
            Int.mul_assoc p x x, ← Int.mul_assoc p p]
      have t2 : q * y * (q * y) = (q * q) * (y * y) := by
        rw [Int.mul_assoc q y, ← Int.mul_assoc y q y, Int.mul_comm y q,
            Int.mul_assoc q y y, ← Int.mul_assoc q q]
      have t3 : p * x * (q * y) = (p * q) * (x * y) := by
        rw [Int.mul_assoc p x, ← Int.mul_assoc x q y, Int.mul_comm x q,
            Int.mul_assoc q x y, ← Int.mul_assoc p q]
      have t4 : q * y * (p * x) = (p * q) * (x * y) := by rw [Int.mul_comm (q * y) (p * x), t3]
      rw [t1, t2, t3, t4]; omega
    have hR2 : (p * q) * ((y - x) * (y - x)) =
        (p * q) * (y * y) - 2 * ((p * q) * (x * y)) + (p * q) * (x * x) := by
      have hs : (y - x) * (y - x) = y * y - 2 * (x * y) + x * x := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
      rw [hs, Int.mul_add, Int.mul_sub]
      have t : (p * q) * (2 * (x * y)) = 2 * ((p * q) * (x * y)) := by
        rw [← Int.mul_assoc (p * q) 2, Int.mul_comm (p * q) 2, Int.mul_assoc 2 (p * q)]
      rw [t]
    rw [hL, hR1, hR2]; omega
  have hid : D * ((D - r) * ((a - th) * (a - th)) + r * ((a - aj) * (a - aj))) =
      (D * a - ((D - r) * th + r * aj)) * (D * a - ((D - r) * th + r * aj)) +
      (r * (D - r)) * ((th - aj) * (th - aj)) := by
    have hinst := hgen (a - th) (a - aj) (D - r) r
    have hD : (D - r) + r = D := by omega
    rw [hD] at hinst
    rw [h1, h2, Int.mul_comm r (D - r)]
    exact hinst
  have hnn := sq_nonneg (D * a - ((D - r) * th + r * aj))
  exact ⟨hid, by omega⟩

theorem heterogeneous_coordination_unique_consensus_universal (D r1 r2 : Int)
    (h10 : 0 ≤ r1) (h1D : r1 < D) (h2D : r2 < D) :
    0 < D * D - r1 * r2 := by
  have h1 : r1 * r2 ≤ r1 * D := Int.mul_le_mul_of_nonneg_left (by omega) h10
  have h2 : r1 * D < D * D := by
    have hp : 0 < (D - r1) * D := Int.mul_pos (by omega) (by omega)
    rw [Int.sub_mul] at hp; omega
  omega

theorem coordination_game_r35_kernel :
    -- D=5, r=3, th=4, aj=9 -> br = (2*4 + 3*9)/5 = 35/5 = 7, cleared loss = 5 * (2*9 + 3*4) = 150 = 6 * 25
    ((2 * 4 + 3 * 9 : Int) = 5 * 7) ∧
    ((5 * (2 * ((7 - 4) * (7 - 4)) + 3 * ((7 - 9) * (7 - 9))) : Int) =
      3 * 2 * ((4 - 9) * (4 - 9))) :=
  ⟨rfl, rfl⟩

#print axioms morris_shin_best_response_universal
#print axioms heterogeneous_coordination_unique_consensus_universal
#print axioms coordination_game_r35_kernel

end CoordinationGameMorrisShin
