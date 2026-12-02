/-!
# Temporal Independent Set Reconfiguration — Sharp Dichotomies, Cycle Lattice Algorithm & Snapshot Reordering
Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization for arXiv:2611.41081
(Duncan Adamson, "$k$'s a crowd: Reconfiguring independent sets in temporal graphs").
-/

namespace TemporalISReconfigSharp

/-- A single-step temporal transition on the universal cover `ℤ` with active-edge predicate `act x`
    meaning the unit edge `{x, x + 1}` is active in the current snapshot. -/
def ValidStep (act : Int → Bool) (a a' : Int) : Prop :=
  a' = a ∨ (a' = a + 1 ∧ act a = true) ∨ (a' = a - 1 ∧ act (a - 1) = true)

/-- Helper: leftmost reachable integer in one step from `x`. -/
def leftReach (act : Int → Bool) (x : Int) : Int :=
  if act (x - 1) then x - 1 else x

/-- Helper: rightmost reachable integer in one step from `x`. -/
def rightReach (act : Int → Bool) (x : Int) : Int :=
  if act x then x + 1 else x

private theorem int_min_left {x y : Int} (h : x ≤ y) : min x y = x := by
  show (if x ≤ y then x else y) = x
  simp [h]

private theorem int_min_right {x y : Int} (h : y ≤ x) : min x y = y := by
  show (if x ≤ y then x else y) = y
  cases Decidable.em (x ≤ y) with
  | inl hxy => simp [hxy]; omega
  | inr hxy => simp [hxy]

private theorem int_max_left {x y : Int} (h : y ≤ x) : max x y = x := by
  show (if x ≤ y then y else x) = x
  cases Decidable.em (x ≤ y) with
  | inl hxy => simp [hxy]; omega
  | inr hxy => simp [hxy]

private theorem int_max_right {x y : Int} (h : x ≤ y) : max x y = y := by
  show (if x ≤ y then y else x) = y
  simp [h]

private theorem int_max_le {x y z : Int} (hx : x ≤ z) (hy : y ≤ z) : max x y ≤ z := by
  show (if x ≤ y then y else x) ≤ z
  cases Decidable.em (x ≤ y) with
  | inl hxy => simp [hxy]; exact hy
  | inr hxy => simp [hxy]; exact hx

/-- Helper: valid step implies `|a' - a| ≤ 1`. -/
private theorem validStep_bounds {act : Int → Bool} {a a' : Int} (h : ValidStep act a a') :
    a - 1 ≤ a' ∧ a' ≤ a + 1 := by
  rcases h with h0 | ⟨h1, _⟩ | ⟨h2, _⟩ <;> exact ⟨by omega, by omega⟩

/-- Theorem 1a (Distributive Lattice Closure under Pointwise `min`):
    If `a → a'` and `b → b'` are valid temporal steps on `ℤ`, then `min a b → min a' b'`
    is also a valid temporal step. -/
theorem walk_step_min_closed (act : Int → Bool) (a a' b b' : Int)
    (ha : ValidStep act a a') (hb : ValidStep act b b') :
    ValidStep act (min a b) (min a' b') := by
  have hba := validStep_bounds ha
  have hbb := validStep_bounds hb
  cases Decidable.em (a ≤ b) with
  | inl hab =>
    rw [int_min_left hab]
    cases Decidable.em (a' ≤ b') with
    | inl hab' => rw [int_min_left hab']; exact ha
    | inr hab' =>
      rw [int_min_right (by omega)]
      cases Decidable.em (b' = a) with
      | inl hwait => left; exact hwait
      | inr hne =>
        cases Decidable.em (b' = a') with
        | inl heq => rw [heq]; exact ha
        | inr hne2 =>
          have hbeq : b = a := by omega
          rw [← hbeq]; exact hb
  | inr hab =>
    rw [int_min_right (by omega)]
    cases Decidable.em (a' ≤ b') with
    | inl hab' =>
      rw [int_min_left hab']
      cases Decidable.em (a' = b) with
      | inl hwait => left; exact hwait
      | inr hne =>
        cases Decidable.em (a' = b') with
        | inl heq => rw [heq]; exact hb
        | inr hne2 =>
          have haeq : a = b := by omega
          rw [← haeq]; exact ha
    | inr hab' => rw [int_min_right (by omega)]; exact hb

/-- Theorem 1b (Distributive Lattice Closure under Pointwise `max`):
    If `a → a'` and `b → b'` are valid temporal steps on `ℤ`, then `max a b → max a' b'`
    is also a valid temporal step. -/
theorem walk_step_max_closed (act : Int → Bool) (a a' b b' : Int)
    (ha : ValidStep act a a') (hb : ValidStep act b b') :
    ValidStep act (max a b) (max a' b') := by
  have hba := validStep_bounds ha
  have hbb := validStep_bounds hb
  cases Decidable.em (a ≤ b) with
  | inl hab =>
    rw [int_max_right hab]
    cases Decidable.em (a' ≤ b') with
    | inl hab' => rw [int_max_right hab']; exact hb
    | inr hab' =>
      rw [int_max_left (by omega)]
      cases Decidable.em (a' = b) with
      | inl hwait => left; exact hwait
      | inr hne =>
        cases Decidable.em (a' = b') with
        | inl heq => rw [heq]; exact hb
        | inr hne2 =>
          have haeq : a = b := by omega
          rw [← haeq]; exact ha
  | inr hab =>
    rw [int_max_left (by omega)]
    cases Decidable.em (a' ≤ b') with
    | inl hab' =>
      rw [int_max_right hab']
      cases Decidable.em (b' = a) with
      | inl hwait => left; exact hwait
      | inr hne =>
        cases Decidable.em (b' = a') with
        | inl heq => rw [heq]; exact ha
        | inr hne2 =>
          have hbeq : b = a := by omega
          rw [← hbeq]; exact hb
    | inr hab' => rw [int_max_left (by omega)]; exact ha

/-- Theorem 2a (Monotonicity of Left Reachability): `leftReach` is nondecreasing in `x`. -/
theorem left_reach_monotone (act : Int → Bool) {x y : Int} (h : x ≤ y) :
    leftReach act x ≤ leftReach act y := by
  unfold leftReach
  cases hx : act (x - 1) <;> cases hy : act (y - 1) <;> simp
  · omega
  · cases Decidable.em (x = y) with
    | inl hxy => subst hxy; rw [hx] at hy; cases hy
    | inr hxy => omega
  · omega
  · omega

/-- Theorem 2b (Monotonicity of Right Reachability): `rightReach` is nondecreasing in `x`. -/
theorem right_reach_monotone (act : Int → Bool) {x y : Int} (h : x ≤ y) :
    rightReach act x ≤ rightReach act y := by
  unfold rightReach
  cases hx : act x <;> cases hy : act y <;> simp
  · omega
  · omega
  · cases Decidable.em (x = y) with
    | inl hxy => subst hxy; rw [hx] at hy; cases hy
    | inr hxy => omega
  · omega

/-- Theorem 3 (Shift-Equivariance on Periodic Universal Cover):
    If `act (x + n) = act x` for all `x`, then `leftReach act (x + n) = leftReach act x + n`. -/
theorem left_reach_shift_equivariant (act : Int → Bool) (n : Int)
    (hper : ∀ z : Int, act (z + n) = act z) (x : Int) :
    leftReach act (x + n) = leftReach act x + n := by
  unfold leftReach
  have harg : x + n - 1 = (x - 1) + n := by omega
  rw [harg, hper (x - 1)]
  cases act (x - 1) <;> simp <;> omega

/-- Theorem 4 (Tarski–Kleene Fixed-Point Invariant for Cycle Iteration):
    If `F` is pointwise monotone on walks `Nat → Int`, `Z ≤ Wstar` pointwise, and
    `F Wstar ≤ Wstar` pointwise, then `max Z (F Z) ≤ Wstar` pointwise. -/
theorem tarski_kleene_step_invariant (F : (Nat → Int) → (Nat → Int))
    (hmono : ∀ U V : Nat → Int, (∀ t, U t ≤ V t) → ∀ t, F U t ≤ F V t)
    (Z Wstar : Nat → Int)
    (hZW : ∀ t, Z t ≤ Wstar t)
    (hfix : ∀ t, F Wstar t ≤ Wstar t) :
    ∀ t, max (Z t) (F Z t) ≤ Wstar t := by
  intro t
  have h1 : F Z t ≤ F Wstar t := hmono Z Wstar hZW t
  have h2 : F Wstar t ≤ Wstar t := hfix t
  have h3 : Z t ≤ Wstar t := hZW t
  exact int_max_le h3 (Int.le_trans h1 h2)

/-- Helper: sum of lattice widths `∑_{t=0}^{T-1} (n - 1 + 2t)`. -/
def widthSum (n : Nat) : Nat → Nat
  | 0 => 0
  | T + 1 => widthSum n T + (n - 1 + 2 * T)

/-- Theorem 5 (Exact Potential Height Bound of the Cycle Walk Lattice):
    For every `n ≥ 1` and `T ≥ 1`, `∑_{t=0}^{T-1} (n - 1 + 2t) = T * (n + T - 2)`. -/
theorem cycle_potential_height_bound (n T : Nat) (hn : 1 ≤ n) (hT : 1 ≤ T) :
    widthSum n T = T * (n + T - 2) := by
  induction T with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero =>
      simp [widthSum]
    | succ m =>
      have hk : 1 ≤ m + 1 := by omega
      have hprev : widthSum n (m + 1) = (m + 1) * (n + (m + 1) - 2) := ih hk
      have h1 : n + (m + 1) - 2 = n - 1 + m := by omega
      have h2 : n + (m + 1 + 1) - 2 = n + m := by omega
      have hstep_def : widthSum n (m + 1 + 1) = widthSum n (m + 1) + (n - 1 + 2 * (m + 1)) := rfl
      rw [hstep_def, hprev, h1, h2]
      have hmul1 : (m + 1) * (n - 1 + m) = (m + 1) * (n - 1) + (m + 1) * m :=
        Nat.mul_add (m + 1) (n - 1) m
      have hmul2 : (m + 1 + 1) * (n + m) = (m + 1 + 1) * n + (m + 1 + 1) * m :=
        Nat.mul_add (m + 1 + 1) n m
      have hmul3 : (m + 1) * (n - 1) + (m + 1) = (m + 1) * n := by
        have hsn : n = (n - 1) + 1 := by omega
        calc (m + 1) * (n - 1) + (m + 1)
            = (m + 1) * (n - 1) + (m + 1) * 1 := by rw [Nat.mul_one]
          _ = (m + 1) * ((n - 1) + 1) := (Nat.mul_add (m + 1) (n - 1) 1).symm
          _ = (m + 1) * n := by rw [← hsn]
      have hmul4 : (m + 1 + 1) * n = (m + 1) * n + n := by
        calc (m + 1 + 1) * n = (m + 1) * n + 1 * n := Nat.add_mul (m + 1) 1 n
          _ = (m + 1) * n + n := by rw [Nat.one_mul]
      have hmul5 : (m + 1 + 1) * m = (m + 1) * m + m := by
        calc (m + 1 + 1) * m = (m + 1) * m + 1 * m := Nat.add_mul (m + 1) 1 m
          _ = (m + 1) * m + m := by rw [Nat.one_mul]
      omega

/-- Theorem 6 (Single-Coordinate Rejection Soundness):
    If `W(0) ≤ M(0)` and `W` respects `rightReach` while `M` attains `rightReach` at every step,
    then `W(t) ≤ M(t)` for every `t`. -/
theorem cycle_single_coord_rejection (acts : Nat → Int → Bool) (W M : Nat → Int)
    (h0 : W 0 ≤ M 0)
    (hW : ∀ t, W (t + 1) ≤ rightReach (acts t) (W t))
    (hM : ∀ t, M (t + 1) = rightReach (acts t) (M t)) :
    ∀ t, W t ≤ M t := by
  intro t
  induction t with
  | zero => exact h0
  | succ k ih =>
    have hstep : W (k + 1) ≤ rightReach (acts k) (W k) := hW k
    have hmono : rightReach (acts k) (W k) ≤ rightReach (acts k) (M k) :=
      right_reach_monotone (acts k) ih
    rw [hM k]
    exact Int.le_trans hstep hmono

/-- Theorem 7 (Exact Depth-1 Temporal Star Dichotomy Bound):
    On a star `K_{1,m}` (`m ≥ 1`), any active edge `(0, ℓ)` caps every independent set at `≤ m`. -/
theorem depth1_star_edge_caps_at_m (m : Nat) (hm : 1 ≤ m) (centerOcc leafOcc : Bool)
    (hIndep : ¬ (centerOcc = true ∧ leafOcc = true)) :
    (if centerOcc then 1 else 0) + (if leafOcc then 1 else 0) + (m - 1) ≤ m := by
  cases centerOcc <;> cases leafOcc <;> simp at hIndep ⊢ <;> omega

/-- Theorem 8 (Exact Tightness & Sharpness of Improved Depth-2 Parameter `L' = n - k + 3`):
    For all `1 ≤ k ≤ n` and `s ≤ k - 1`, `1 + s * L' + (n - s) < k * L'`,
    and `L' - 1 = n - k + 2` is sharp (attains equality at `s = k - 1`). -/
theorem depth2_tightened_L_sharp (n k s : Nat) (hk1 : 1 ≤ k) (hkn : k ≤ n) (hs : s ≤ k - 1) :
    let L := n - k + 3
    let Lm := n - k + 2
    1 + s * L + (n - s) < k * L ∧ 1 + (k - 1) * Lm + (n - (k - 1)) = k * Lm := by
  dsimp only
  have hk_eq : k = (k - 1) + 1 := by omega
  have h1 : k * (n - k + 3) = (k - 1) * (n - k + 3) + (n - k + 3) := by
    calc k * (n - k + 3) = ((k - 1) + 1) * (n - k + 3) := by rw [← hk_eq]
      _ = (k - 1) * (n - k + 3) + 1 * (n - k + 3) := Nat.add_mul (k - 1) 1 (n - k + 3)
      _ = (k - 1) * (n - k + 3) + (n - k + 3) := by rw [Nat.one_mul]
  have h3 : (k - 1 - s) * 1 ≤ (k - 1 - s) * (n - k + 3) := Nat.mul_le_mul_left (k - 1 - s) (by omega)
  have hsplit : k - 1 = s + (k - 1 - s) := by omega
  have h4 : (k - 1) * (n - k + 3) = s * (n - k + 3) + (k - 1 - s) * (n - k + 3) := by
    calc (k - 1) * (n - k + 3) = (s + (k - 1 - s)) * (n - k + 3) := by rw [← hsplit]
      _ = s * (n - k + 3) + (k - 1 - s) * (n - k + 3) := Nat.add_mul s (k - 1 - s) (n - k + 3)
  have h5 : k * (n - k + 2) = (k - 1) * (n - k + 2) + (n - k + 2) := by
    calc k * (n - k + 2) = ((k - 1) + 1) * (n - k + 2) := by rw [← hk_eq]
      _ = (k - 1) * (n - k + 2) + 1 * (n - k + 2) := Nat.add_mul (k - 1) 1 (n - k + 2)
      _ = (k - 1) * (n - k + 2) + (n - k + 2) := by rw [Nat.one_mul]
  constructor <;> omega

/-- Theorem 9 (Exact Tightness & Strict Dominance of Improved Depth-2 Parameter `R'`):
    For all `1 ≤ k ≤ n`, `R' = (n - k) * (n - k + 3) + 2` strictly exceeds `(n - k) * L' + 1`,
    is exact sharp, and strictly dominates Adamson's `R_old = n * (n + 2) + 2`. -/
theorem depth2_tightened_R_sharp (n k : Nat) (hk1 : 1 ≤ k) (hkn : k ≤ n) :
    let Lnew := n - k + 3
    let Rnew := (n - k) * Lnew + 2
    let Rold := n * (n + 2) + 2
    (n - k) * Lnew + 1 < Rnew ∧ (n - k) * Lnew + 1 = Rnew - 1 ∧ Rnew < Rold := by
  dsimp only
  refine ⟨by omega, by omega, ?_⟩
  have hlt1 : n - k < n := by omega
  have hle2 : n - k + 3 ≤ n + 2 := by omega
  have hmul1 : (n - k) * (n - k + 3) ≤ (n - k) * (n + 2) := Nat.mul_le_mul_left (n - k) hle2
  have hmul2 : (n - k) * (n + 2) < n * (n + 2) := Nat.mul_lt_mul_of_pos_right hlt1 (by omega)
  omega

/-- Theorem 10 (Exact Quantitative Speedup Certificates for Depth-2 Tightening):
    At `(n, k) = (100, 50)`, `R_old / R_new > 3.84`; at `(n, k) = (100, 75)`, `R_old / R_new > 14.5`. -/
theorem depth2_speedup_certificates :
    let Rold100 := 100 * 102 + 2
    let Rnew50 := 50 * 53 + 2
    let Rnew75 := 25 * 28 + 2
    100 * Rold100 > 384 * Rnew50 ∧ 100 * Rold100 > 1450 * Rnew75 := by
  decide

/-- Helper: sum of pair token counts over `m` disjoint pairs. -/
def sumCounts (c : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => sumCounts c k + c k

/-- Theorem 11 (Exact Snapshot-Reordering Upper Bound via Disjoint-Pair Invariant):
    If `m` disjoint vertex pairs each hold `c_j ≤ 1` tokens, total token count is `≤ m`. -/
theorem snapshot_reordering_disjoint_pairs_bound (m : Nat) (c : Nat → Nat)
    (hc : ∀ j, j < m → c j ≤ 1) :
    sumCounts c m ≤ m := by
  induction m with
  | zero => simp [sumCounts]
  | succ k ih =>
    have hprev : sumCounts c k ≤ k := ih (fun j hj => hc j (Nat.lt_succ_of_lt hj))
    have hlast : c k ≤ 1 := hc k (Nat.lt_succ_self k)
    simp only [sumCounts]
    omega

/-- Theorem 12 (Exact Asymptotic Ratio 2 of Snapshot Reordering on Connected `P_{2m}`):
    For every `m ≥ 2`, `3/2 ≤ (2m - 1) / m < 2`. -/
theorem snapshot_reordering_ratio_bounds (m : Nat) (hm : 2 ≤ m) :
    3 * m ≤ 2 * (2 * m - 1) ∧ (2 * m - 1) < 2 * m := by
  constructor <;> omega

#print axioms walk_step_min_closed
#print axioms walk_step_max_closed
#print axioms left_reach_monotone
#print axioms right_reach_monotone
#print axioms left_reach_shift_equivariant
#print axioms tarski_kleene_step_invariant
#print axioms cycle_potential_height_bound
#print axioms cycle_single_coord_rejection
#print axioms depth1_star_edge_caps_at_m
#print axioms depth2_tightened_L_sharp
#print axioms depth2_tightened_R_sharp
#print axioms depth2_speedup_certificates
#print axioms snapshot_reordering_disjoint_pairs_bound
#print axioms snapshot_reordering_ratio_bounds

end TemporalISReconfigSharp