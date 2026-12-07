namespace SupercompactPrikryIterations

/-- Strictly monotone critical sequence witness `kappa(n)`. -/
def critSeq : Nat -> Nat
  | 0 => 10
  | n + 1 => 2 * critSeq n + 5

/-- Iterated ultrapower factor map model `jMap m n x` preserving composition. -/
def jStep (step x : Nat) : Nat := 2 * x + (step + 1)

def jMapAux : Nat -> Nat -> Nat -> Nat
  | _, 0, x => x
  | m, k + 1, x => jStep (m + k) (jMapAux m k x)

def jMap (m n x : Nat) : Nat :=
  jMapAux m (n - m) x

/-- Canonical `i`-th seed at iteration length `n` (`i < n`). -/
def canonSeed (n i : Nat) : Nat := jMap (i + 1) n (i + 10)

/-- Finite prefix supremum of the critical sequence (Kunen bound). -/
def kunenSup : Nat -> Nat
  | 0 => critSeq 0
  | n + 1 => max (kunenSup n) (critSeq (n + 1))

/-- Helper `Nat.ble n n = true` and `(n == n) = true` without free-var captures. -/
def solovayProj (alpha0 y : Nat) : Nat :=
  cond (Nat.ble alpha0 y) alpha0 y

private theorem ble_self_true (n : Nat) : Nat.ble n n = true := by
  induction n with
  | zero => rfl
  | succ k ih => exact ih

private theorem beq_self_true (n : Nat) : (n == n) = true := by
  induction n with
  | zero => rfl
  | succ k ih => exact ih

theorem critSeq_zero : critSeq 0 = 10 := rfl

theorem critSeq_step (n : Nat) : critSeq n < critSeq (n + 1) := by
  change critSeq n < 2 * critSeq n + 5
  have h1 : critSeq n <= 2 * critSeq n := by
    rw [Nat.two_mul]
    exact Nat.le_add_right (critSeq n) (critSeq n)
  exact Nat.lt_of_le_of_lt h1 (Nat.lt_add_of_pos_right (by decide : 0 < 5))

theorem critSeq_mono (m n : Nat) (h : m <= n) : critSeq m <= critSeq n := by
  induction n with
  | zero =>
      have hm0 : m = 0 := Nat.eq_zero_of_le_zero h
      rw [hm0]
      exact Nat.le_refl (critSeq 0)
  | succ k ih =>
      cases Nat.eq_or_lt_of_le h with
      | inl heq =>
          rw [heq]
          exact Nat.le_refl (critSeq (k + 1))
      | inr hlt =>
          have hm : m <= k := Nat.le_of_lt_succ hlt
          exact Nat.le_trans (ih hm) (Nat.le_of_lt (critSeq_step k))

theorem critSeq_strict_mono (m n : Nat) (h : m < n) : critSeq m < critSeq n := by
  cases n with
  | zero => cases h
  | succ k =>
      have hm : m <= k := Nat.le_of_lt_succ h
      exact Nat.lt_of_le_of_lt (critSeq_mono m k hm) (critSeq_step k)

theorem jMap_diag (m x : Nat) : jMap m m x = x := by
  change jMapAux m (m - m) x = x
  rw [Nat.sub_self]
  rfl

theorem jMap_step_right (m k x : Nat) :
    jMap m (m + k + 1) x = jStep (m + k) (jMap m (m + k) x) := by
  change jMapAux m ((m + k + 1) - m) x = jStep (m + k) (jMapAux m ((m + k) - m) x)
  have h1 : (m + k + 1) - m = k + 1 := by
    rw [Nat.add_assoc, Nat.add_comm m (k + 1), Nat.add_sub_cancel]
  have h2 : (m + k) - m = k := by
    rw [Nat.add_comm m k, Nat.add_sub_cancel]
  rw [h1, h2]
  rfl

theorem jMap_comp_add (m k t x : Nat) :
    jMap m (m + k + t) x = jMap (m + k) (m + k + t) (jMap m (m + k) x) := by
  induction t with
  | zero =>
      rw [Nat.add_zero, jMap_diag]
  | succ u ih =>
      have ha : m + k + u + 1 = m + (k + u) + 1 := by rw [Nat.add_assoc m k u]
      change jMap m (m + k + u + 1) x = jMap (m + k) ((m + k) + u + 1) (jMap m (m + k) x)
      rw [ha, jMap_step_right m (k + u), <- ha]
      rw [jMap_step_right (m + k) u, <- Nat.add_assoc m k u, ih]

theorem jStep_strict_mono (step x y : Nat) (h : x < y) : jStep step x < jStep step y := by
  change 2 * x + (step + 1) < 2 * y + (step + 1)
  have h2 : 2 * x < 2 * y := by
    rw [Nat.two_mul x, Nat.two_mul y]
    exact Nat.add_lt_add h h
  exact Nat.add_lt_add_right h2 (step + 1)

theorem factor_triangle_check : jMap 0 3 7 = jMap 1 3 (jMap 0 1 7) := by decide

theorem factor_triangle_four : jMap 0 4 3 = jMap 2 4 (jMap 0 2 3) := by decide

theorem canonSeed_n4_01 : canonSeed 4 0 != canonSeed 4 1 := by decide

theorem canonSeed_n4_12 : canonSeed 4 1 != canonSeed 4 2 := by decide

theorem canonSeed_n4_23 : canonSeed 4 2 != canonSeed 4 3 := by decide

theorem kunenSup_ge (i n : Nat) (hin : i <= n) : critSeq i <= kunenSup n := by
  induction n with
  | zero =>
      have hi : i = 0 := Nat.eq_zero_of_le_zero hin
      rw [hi]
      exact Nat.le_refl (critSeq 0)
  | succ k ih =>
      change critSeq i <= max (kunenSup k) (critSeq (k + 1))
      cases Nat.eq_or_lt_of_le hin with
      | inl heq =>
          rw [heq]
          exact Nat.le_max_right (kunenSup k) (critSeq (k + 1))
      | inr hlt =>
          exact Nat.le_trans (ih (Nat.le_of_lt_succ hlt)) (Nat.le_max_left (kunenSup k) (critSeq (k + 1)))

theorem kunenSup_eq_top (n : Nat) : kunenSup n = critSeq n := by
  induction n with
  | zero => rfl
  | succ k ih =>
      change max (kunenSup k) (critSeq (k + 1)) = critSeq (k + 1)
      rw [ih]
      exact Nat.max_eq_right (Nat.le_of_lt (critSeq_step k))

theorem solovayProj_idempotent (a y : Nat) :
    solovayProj a (solovayProj a y) = solovayProj a y := by
  change cond (Nat.ble a (cond (Nat.ble a y) a y)) a (cond (Nat.ble a y) a y) =
    cond (Nat.ble a y) a y
  cases h : Nat.ble a y
  case true =>
    change cond (Nat.ble a a) a a = a
    rw [ble_self_true a]
    rfl
  case false =>
    change cond (Nat.ble a y) a y = y
    rw [h]
    rfl

theorem solovay_disjoint_witness (f_y x : Nat) (h1 : f_y = x) (h2 : f_y != x) : False := by
  rw [h1] at h2
  change (! (x == x)) = true at h2
  rw [beq_self_true x] at h2
  cases h2

theorem solovay_strict_trunc (a y : Nat) (h : a < y) : solovayProj a y < y := by
  change cond (Nat.ble a y) a y < y
  have hb : Nat.ble a y = true := Nat.ble_eq_true_of_le (Nat.le_of_lt h)
  rw [hb]
  exact h

theorem prikry_tail_nonempty (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem critSeq_0_lt_3 : critSeq 0 < critSeq 3 := by decide

end SupercompactPrikryIterations
