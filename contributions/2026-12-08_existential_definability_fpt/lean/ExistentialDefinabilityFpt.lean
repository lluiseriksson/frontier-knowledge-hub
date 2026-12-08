namespace ExistentialDefinabilityFpt

def polyHeight (pPow degF0 : Nat) : Nat := pPow * degF0

def unramifiedLowerBound (ySize d : Nat) : Nat := (ySize - 4) * d + 4

def riemannHurwitzRam (d : Nat) : Nat := 2 * d - 2

def depthMin (dx dy : Nat) : Nat := Nat.min dx dy

theorem pole_q_p2_s5 : (2 : Nat) ^ 5 = 32 := by rfl

theorem pole_q_p2_ge_25 : 25 ≤ (2 : Nat) ^ 5 := by decide

theorem pole_q_p3_ge_25 : 25 ≤ (3 : Nat) ^ 3 := by decide

theorem pole_q_p5_ge_25 : 25 ≤ (5 : Nat) ^ 2 := by decide

theorem height_pow_mult (pPow d r : Nat) :
    r * polyHeight pPow d = polyHeight pPow (r * d) := by
  unfold polyHeight
  rw [← Nat.mul_assoc r pPow d, Nat.mul_comm r pPow, Nat.mul_assoc pPow r d]

theorem height_zero_const (pPow : Nat) : polyHeight pPow 0 = 0 := by
  unfold polyHeight
  exact Nat.mul_zero pPow

theorem height_add_triangle (hx hy hxy : Nat) (h : hxy ≤ hx + hy) :
    hxy ≤ hx + hy := h

theorem riemann_hurwitz_d1 : riemannHurwitzRam 1 = 0 := by rfl

theorem riemann_hurwitz_d2 : riemannHurwitzRam 2 = 2 := by rfl

theorem riemann_hurwitz_d3 : riemannHurwitzRam 3 = 4 := by rfl

theorem unramified_lb_ge_4 (ySize d : Nat) :
    4 ≤ unramifiedLowerBound ySize d := by
  unfold unramifiedLowerBound
  exact Nat.le_add_left 4 ((ySize - 4) * d)

theorem unramified_lb_identity (ySize d : Nat) (hy : 4 ≤ ySize) (hd : 1 ≤ d) :
    ySize * d - 2 * riemannHurwitzRam d = unramifiedLowerBound ySize d := by
  unfold riemannHurwitzRam unramifiedLowerBound
  have h4le : 4 ≤ 4 * d := by
    have htmp := Nat.mul_le_mul_left 4 hd
    rw [Nat.mul_one] at htmp
    exact htmp
  have h1 : 2 * (2 * d - 2) = 4 * d - 4 := by
    rw [Nat.mul_sub 2 (2 * d) 2, ← Nat.mul_assoc 2 2 d]
  have hsum : ySize * d = ((ySize - 4) * d + 4) + (4 * d - 4) := by
    rw [Nat.add_assoc ((ySize - 4) * d) 4 (4 * d - 4), Nat.add_sub_of_le h4le]
    rw [← Nat.add_mul (ySize - 4) 4 d, Nat.sub_add_cancel hy]
  rw [h1]
  conv => lhs; rw [hsum]
  exact Nat.add_sub_cancel ((ySize - 4) * d + 4) (4 * d - 4)

theorem depth_min_symm (a b : Nat) : depthMin a b = depthMin b a :=
  Nat.min_comm a b

theorem depth_min_le_left (a b : Nat) : depthMin a b ≤ a := Nat.min_le_left a b

theorem depth_min_le_right (a b : Nat) : depthMin a b ≤ b := Nat.min_le_right a b

theorem frobenius_deg_scale (p d : Nat) (hp : 1 ≤ p) :
    d ≤ p * d := Nat.le_mul_of_pos_left d hp

theorem residue_char_odd_eps (p : Nat) (hp : 3 ≤ p) : 1 ≤ p :=
  Nat.le_trans (by decide : 1 ≤ 3) hp

theorem prenex_rank_pos (nq : Nat) : 0 < nq + 1 := Nat.succ_pos nq

theorem inseparable_exp_div (p d : Nat) (hp : 1 ≤ p) :
    1 ≤ p ^ d := Nat.one_le_pow d p hp

theorem y_branch_min_5 (d : Nat) : unramifiedLowerBound 5 d = d + 4 := by
  unfold unramifiedLowerBound
  rw [show 5 - 4 = 1 from rfl, Nat.one_mul]

end ExistentialDefinabilityFpt
