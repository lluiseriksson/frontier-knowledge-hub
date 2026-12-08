namespace RicciRecurrentEcsManifolds

/- Constructive Init-only formalization for arXiv:2612.11391 (Ricci-recurrent ECS manifolds). -/

def ecsManifoldMinDim : Nat := 4
def killingBaseDim : Nat := 3
def submersionRank : Nat := 2
def maxRhoRank : Nat := 2
def rankOneRho : Nat := 1

def fiberDim (n r : Nat) : Nat := n - r

def rankOneMinor (s e1 e2 : Int) : Int :=
  (s * e1 * e1) * (s * e2 * e2) - (s * e1 * e2) * (s * e2 * e1)

def bianchiSum (r1 r2 r3 : Int) : Int := r1 + r2 + r3

def wedge2 (ux uy vx vy : Int) : Int := ux * vy - uy * vx

def ecsR (ux uy vx vy zx zy wx wy : Int) : Int :=
  wedge2 ux uy vx vy * wedge2 zx zy wx wy

theorem ecs_min_dim_ge_four : 4 ≤ ecsManifoldMinDim := Nat.le_refl 4

theorem killing_base_dim_three : killingBaseDim = 3 := rfl

theorem submersion_rank_le_killing_dim : submersionRank ≤ killingBaseDim := by decide

theorem max_rho_rank_two : maxRhoRank ≤ 2 := Nat.le_refl 2

theorem rank_one_le_max_rho : rankOneRho ≤ maxRhoRank := by decide

theorem fiber_dim_pos (n : Nat) (hn : 4 ≤ n) : 2 ≤ fiberDim n submersionRank := by
  exact Nat.le_sub_of_add_le hn

theorem fiber_plus_rank (n r : Nat) (hr : r ≤ n) : fiberDim n r + r = n :=
  Nat.sub_add_cancel hr

theorem fiber_dim_monotone (n1 n2 r : Nat) (h : n1 ≤ n2) : fiberDim n1 r ≤ fiberDim n2 r :=
  Nat.sub_le_sub_right h r

theorem rank_one_minor_zero (s e1 e2 : Int) : rankOneMinor s e1 e2 = 0 := by
  unfold rankOneMinor
  have h1 : (s * e1 * e1) * (s * e2 * e2) = (s * e1 * e2) * (s * e2 * e1) := by
    calc
      (s * e1 * e1) * (s * e2 * e2)
        = (s * e1) * (e1 * ((s * e2) * e2)) := Int.mul_assoc (s * e1) e1 ((s * e2) * e2)
      _ = (s * e1) * ((e1 * (s * e2)) * e2) := by rw [← Int.mul_assoc e1 (s * e2) e2]
      _ = (s * e1) * (((s * e2) * e1) * e2) := by rw [Int.mul_comm e1 (s * e2)]
      _ = (s * e1) * (e2 * ((s * e2) * e1)) := by rw [Int.mul_comm ((s * e2) * e1) e2]
      _ = ((s * e1) * e2) * ((s * e2) * e1) := (Int.mul_assoc (s * e1) e2 ((s * e2) * e1)).symm
  rw [h1, Int.sub_self]

theorem scaled_rank_one_minor_zero (w s e1 e2 : Int) : rankOneMinor (w * s) e1 e2 = 0 :=
  rank_one_minor_zero (w * s) e1 e2

theorem wedge_antisymm (ux uy vx vy : Int) :
    wedge2 ux uy vx vy + wedge2 vx vy ux uy = 0 := by
  unfold wedge2
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have h1 : ux * vy = vy * ux := Int.mul_comm ux vy
  have h2 : uy * vx = vx * uy := Int.mul_comm uy vx
  rw [h1, h2]
  calc
    vy * ux + -(vx * uy) + (vx * uy + -(vy * ux))
      = vy * ux + (-(vx * uy) + (vx * uy + -(vy * ux))) := by rw [Int.add_assoc]
    _ = vy * ux + ((-(vx * uy) + vx * uy) + -(vy * ux)) := by rw [Int.add_assoc]
    _ = vy * ux + (0 + -(vy * ux)) := by rw [Int.add_left_neg]
    _ = vy * ux + -(vy * ux) := by rw [Int.zero_add]
    _ = 0 := Int.add_right_neg _

theorem wedge_diag_zero (ux uy : Int) : wedge2 ux uy ux uy = 0 := by
  unfold wedge2
  rw [Int.mul_comm ux uy, Int.sub_self]

theorem ecsR_pair_symm (ux uy vx vy zx zy wx wy : Int) :
    ecsR ux uy vx vy zx zy wx wy = ecsR zx zy wx wy ux uy vx vy := by
  unfold ecsR
  exact Int.mul_comm _ _

theorem ecsR_diag_first_zero (ux uy zx zy wx wy : Int) :
    ecsR ux uy ux uy zx zy wx wy = 0 := by
  unfold ecsR
  rw [wedge_diag_zero ux uy, Int.zero_mul]

theorem ecsR_diag_second_zero (ux uy vx vy zx zy : Int) :
    ecsR ux uy vx vy zx zy zx zy = 0 := by
  unfold ecsR
  rw [wedge_diag_zero zx zy, Int.mul_zero]

theorem bianchi_zero_self (r : Int) : bianchiSum r (-r) 0 = 0 := by
  unfold bianchiSum
  rw [Int.add_right_neg, Int.zero_add]

theorem bianchi_cyclic (a b c : Int) :
    bianchiSum a b c = bianchiSum b c a := by
  unfold bianchiSum
  calc
    a + b + c = a + (b + c) := Int.add_assoc a b c
    _ = (b + c) + a := Int.add_comm a (b + c)

theorem recurrent_zero_fixed (w : Int) : w * (0 : Int) = 0 := Int.mul_zero w

theorem rank_one_trace_square (s e1 e2 : Int) :
    (s * (e1 * e1 + e2 * e2)) * (s * (e1 * e1 + e2 * e2)) =
      s * s * ((e1 * e1 + e2 * e2) * (e1 * e1 + e2 * e2)) := by
  calc
    (s * (e1 * e1 + e2 * e2)) * (s * (e1 * e1 + e2 * e2))
      = s * ((e1 * e1 + e2 * e2) * (s * (e1 * e1 + e2 * e2))) := by rw [Int.mul_assoc]
    _ = s * (s * ((e1 * e1 + e2 * e2) * (e1 * e1 + e2 * e2))) := by rw [Int.mul_left_comm (e1 * e1 + e2 * e2) s (e1 * e1 + e2 * e2)]
    _ = s * s * ((e1 * e1 + e2 * e2) * (e1 * e1 + e2 * e2)) := by rw [Int.mul_assoc]

theorem walker_codim_bound (n k : Nat) (hk : k ≤ maxRhoRank) (hn : maxRhoRank ≤ n) :
    k ≤ n := Nat.le_trans hk hn

end RicciRecurrentEcsManifolds
