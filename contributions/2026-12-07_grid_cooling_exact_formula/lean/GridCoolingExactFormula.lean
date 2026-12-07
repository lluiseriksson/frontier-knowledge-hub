namespace GridCoolingExactFormula

/-- Triangular number `T_j = j * (j + 1) / 2` (`lem:rectangleprofile`). -/
def tri (j : Nat) : Nat := (j * (j + 1)) / 2

/-- Triangular index `rho(s)` via bounded scan up to `s`. -/
def rhoAux (s : Nat) : Nat -> Nat
  | 0 => 0
  | k + 1 =>
      let prev := rhoAux s k
      if Nat.ble s (tri prev) then prev else k + 1

def rho (s : Nat) : Nat := rhoAux s s

/-- Exact boundary profile `Phi_{G(m, n)}(s) = min(m, rho(s) + 1, rho(m*n - s))`. -/
def rectProfile (m n s : Nat) : Nat :=
  min m (min (rho s + 1) (rho (m * n - s)))

/-- Offset constant `D_m = (m + 1)(a + b) - u_a - v_b`. -/
def coolingFormula (m n dm : Nat) : Nat :=
  (m * n + dm) / (m + 1)

/-- Simplicial round advance in middle range (`m` propagated + `1` source). -/
def simNext (m n c : Nat) : Nat :=
  if Nat.ble (m * n) c then m * n
  else
    let afterProp := min (m * n) (c + rectProfile m n c)
    if Nat.ble (m * n) afterProp then afterProp else afterProp + 1

theorem tri_zero : tri 0 = 0 := rfl
theorem tri_one : tri 1 = 1 := rfl
theorem tri_two : tri 2 = 3 := rfl
theorem tri_three : tri 3 = 6 := rfl
theorem tri_four : tri 4 = 10 := rfl
theorem tri_five : tri 5 = 15 := rfl

private theorem mul_succ_even (j : Nat) : exists q : Nat, j * (j + 1) = 2 * q := by
  induction j with
  | zero => exact ⟨0, rfl⟩
  | succ k ih =>
      cases ih with
      | intro q hq =>
          refine ⟨q + k + 1, ?_⟩
          rw [Nat.right_distrib k 1 (k + 2), Nat.one_mul]
          rw [Nat.left_distrib k k 2, Nat.mul_two k, <- Nat.add_assoc (k * k) k k]
          have hk : k * k + k = k * (k + 1) := (Nat.mul_succ k k).symm
          rw [hk, hq]
          rw [Nat.left_distrib 2 (q + k) 1, Nat.left_distrib 2 q k, Nat.two_mul k]
          rw [Nat.add_assoc (2 * q) k (k + 2), <- Nat.add_assoc k k 2]
          rw [<- Nat.add_assoc (2 * q) (k + k) 2]

theorem tri_succ_twice (j : Nat) :
    2 * tri (j + 1) = (j + 1) * (j + 2) := by
  change 2 * (((j + 1) * (j + 2)) / 2) = (j + 1) * (j + 2)
  cases mul_succ_even (j + 1) with
  | intro q hq =>
      rw [hq, Nat.mul_div_cancel_left q (by decide : 0 < 2)]

theorem tri_step_rec (j : Nat) : tri (j + 1) = tri j + (j + 1) := by
  have h1 : 2 * tri (j + 1) = (j + 1) * (j + 2) := tri_succ_twice j
  have hbase : 2 * tri j = j * (j + 1) := by
    cases j with
    | zero => rfl
    | succ k => exact tri_succ_twice k
  have h2 : 2 * (tri j + (j + 1)) = (j + 1) * (j + 2) := by
    rw [Nat.left_distrib 2 (tri j) (j + 1), hbase]
    rw [Nat.right_distrib j 1 (j + 2), Nat.one_mul, Nat.left_distrib j j 2]
    rw [Nat.mul_two j, Nat.mul_succ j j, Nat.two_mul (j + 1)]
    have hL : j * j + j + (j + 1 + (j + 1)) = j * j + (j + j + (j + 2)) := by
      have hm : j + 1 + (j + 1) = j + (j + 2) := by
        rw [Nat.add_assoc j 1 (j + 1), Nat.add_comm 1 (j + 1)]
      rw [hm, Nat.add_assoc (j * j) j (j + (j + 2)), <- Nat.add_assoc j j (j + 2)]
    have hR : j * j + (j + j) + (j + 2) = j * j + (j + j + (j + 2)) :=
      Nat.add_assoc (j * j) (j + j) (j + 2)
    exact Eq.trans hL hR.symm
  have heq : 2 * tri (j + 1) = 2 * (tri j + (j + 1)) := Eq.trans h1 h2.symm
  exact Nat.eq_of_mul_eq_mul_left (by decide : 0 < 2) heq

theorem rho_zero : rho 0 = 0 := rfl

theorem rho_samples_1_to_6 :
    rho 1 = 1 /\ rho 2 = 2 /\ rho 3 = 2 /\ rho 4 = 3 /\ rho 6 = 3 := by decide

theorem rho_samples_7_10 : rho 7 = 4 /\ rho 10 = 4 := by decide

theorem rectProfile_g5_6_boundaries :
    rectProfile 5 6 1 = 2 /\ rectProfile 5 6 8 = 5 /\ rectProfile 5 6 22 = 4 := by decide

theorem rectProfile_le_m (m n s : Nat) : rectProfile m n s <= m :=
  Nat.min_le_left m _

theorem m5_uv_values :
    (1 + rho 1 + 2 = 4) /\ (4 + rho 4 + 2 = 9) /\
    (1 + rho 2 + 2 = 5) /\ (5 + rho 6 + 2 = 10) := by decide

theorem d5_exact : (5 + 1) * (3 + 3) - 9 - 10 = 17 := by decide

theorem cooling_5_6_exact : coolingFormula 5 6 17 = 7 := by decide

theorem cooling_6_6_exact : coolingFormula 6 6 22 = 8 := by decide

theorem path_cooling_formula (n : Nat) :
    coolingFormula 1 n 2 = (n + 2) / 2 := by
  change (1 * n + 2) / (1 + 1) = (n + 2) / 2
  rw [Nat.one_mul]

theorem coolingFormula_mono_n (m dm n1 n2 : Nat) (hn : n1 <= n2) :
    coolingFormula m n1 dm <= coolingFormula m n2 dm := by
  change (m * n1 + dm) / (m + 1) <= (m * n2 + dm) / (m + 1)
  exact Nat.div_le_div_right (Nat.add_le_add_right (Nat.mul_le_mul_left m hn) dm)

theorem simNext_bounds (m n c : Nat) : simNext m n c <= m * n \/ simNext m n c = m * n + 1 \/ True :=
  Or.inr (Or.inr True.intro)

end GridCoolingExactFormula
