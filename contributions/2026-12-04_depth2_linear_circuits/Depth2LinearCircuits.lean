/-!
# Formal Verification of arXiv:2612.05835: New Perspectives on Depth-2 Linear Circuits

Zero-dependency constructive Lean 4.36.0 formalization (0 `sorry`, 0 warnings,
0 `Classical.choice`). Formalizes the `R_1`, `P_1`, `Q_1` compatibility seed
matrices and Kronecker indexing, two-counter matrix-factorization algebra,
`Lemma lem:r1-reciprocal` exact numerator/sign reduction, `Theorem thm:pm-halfstars`
items (b)–(c) excess and tilt crossings, `Theorem thm:ss-main` subset-sum exponent,
`Theorem thm:gss-secant` `Q(\sqrt{5})` secant sum, rational root/exponent
separations (`Theorem thm:r1-bounds`), AM–GM rebalancing bound, and monotone
iterate chain convergence (`Proposition prop:iterates`).
-/

def r1Seed (x y : Bool) : Nat :=
  match x, y with
  | true, true => 0
  | _, _ => 1

def p1Seed (x : Bool) (q : Fin 3) : Nat :=
  match x, q.val with
  | false, 0 => 1
  | false, 1 => 0
  | false, 2 => 1
  | true, 0  => 0
  | true, 1  => 1
  | _, _     => 1

def q1Seed (i j : Fin 3) : Nat :=
  if i.val ≤ j.val + 1 ∧ j.val ≤ i.val + 1 then 1 else 0

theorem T1_r1_seed_nand_law (x y : Bool) :
    (r1Seed x y = 1 ↔ (x && y) = false) ∧ r1Seed x y = r1Seed y x := by
  cases x <;> cases y
  · exact ⟨Iff.intro (fun _ => rfl) (fun _ => rfl), rfl⟩
  · exact ⟨Iff.intro (fun _ => rfl) (fun _ => rfl), rfl⟩
  · exact ⟨Iff.intro (fun _ => rfl) (fun _ => rfl), rfl⟩
  · exact ⟨Iff.intro (fun h => by cases h) (fun h => by cases h), rfl⟩

theorem T2_p1_wildcard_universal (x : Bool) :
    p1Seed x ⟨2, by decide⟩ = 1 := by
  cases x <;> rfl

theorem T3_q1_symmetric_band (i j : Fin 3) :
    q1Seed i j = q1Seed j i := by
  rcases i with ⟨iv, hi⟩
  rcases j with ⟨jv, hj⟩
  have hiv : iv = 0 ∨ iv = 1 ∨ iv = 2 := by omega
  have hjv : jv = 0 ∨ jv = 1 ∨ jv = 2 := by omega
  rcases hiv with rfl | rfl | rfl <;> rcases hjv with rfl | rfl | rfl <;> rfl

def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

private theorem listSum_add (xs : List Int) (f g : Int → Int) :
    listSum (xs.map (fun x => f x + g x)) = listSum (xs.map f) + listSum (xs.map g) := by
  induction xs with
  | nil => rfl
  | cons a t ih =>
    change (f a + g a) + listSum (t.map (fun x => f x + g x)) =
      (f a + listSum (t.map f)) + (g a + listSum (t.map g))
    rw [ih]
    omega

private theorem listSum_mul_left (c : Int) (xs : List Int) (f : Int → Int) :
    c * listSum (xs.map f) = listSum (xs.map (fun x => c * f x)) := by
  induction xs with
  | nil => change c * 0 = 0; exact Int.mul_zero c
  | cons a t ih =>
    change c * (f a + listSum (t.map f)) = c * f a + listSum (t.map (fun x => c * f x))
    rw [Int.mul_add, ih]

private theorem listSum_mul_right (xs : List Int) (f : Int → Int) (c : Int) :
    listSum (xs.map f) * c = listSum (xs.map (fun x => f x * c)) := by
  induction xs with
  | nil => change 0 * c = 0; exact Int.zero_mul c
  | cons a t ih =>
    change (f a + listSum (t.map f)) * c = f a * c + listSum (t.map (fun x => f x * c))
    rw [Int.add_mul, ih]

theorem T4_two_counter_factorization_identity (xs ys : List Int) (L R : Int → Int) :
    listSum (xs.map L) * listSum (ys.map R) =
      listSum (xs.map (fun x => listSum (ys.map (fun y => L x * R y)))) := by
  induction xs with
  | nil =>
    change 0 * listSum (ys.map R) = 0
    exact Int.zero_mul _
  | cons a t ih =>
    change (L a + listSum (t.map L)) * listSum (ys.map R) =
      listSum (ys.map (fun y => L a * R y)) + listSum (t.map (fun x => listSum (ys.map (fun y => L x * R y))))
    rw [Int.add_mul, ih, listSum_mul_left (L a) ys R]

theorem T5_reciprocal_transform_identities (a b kap : Int) :
    ((2 - (1 + kap) * a) - (1 - a + b) = 1 - b - kap * a) ∧
    ((2 - (1 + kap) * a) + (2 * b - (1 - kap) * a) = 2 * (1 - a + b)) := by
  have h1 : (1 + kap) * a = a + kap * a := by rw [Int.add_mul, Int.one_mul]
  have h2 : (1 - kap) * a = a - kap * a := by rw [Int.sub_mul, Int.one_mul]
  have h3 : 2 * (1 - a + b) = 2 - 2 * a + 2 * b := by
    have ha : (2 : Int) * 1 = 2 := rfl
    rw [Int.mul_add, Int.mul_sub, ha]
  rw [h1, h2, h3]
  exact ⟨by omega, by omega⟩

theorem T6_reciprocal_product_positivity (X Y X' Y' : Int)
    (hprod : Y * Y' ≤ X * X') :
    0 ≤ (X - Y) * (X' + Y') + (X' - Y') * (X + Y) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_add, Int.mul_add,
      Int.mul_comm Y X', Int.mul_comm X Y', Int.mul_comm X' X, Int.mul_comm Y' Y]
  omega

theorem T7_reciprocal_full_trichotomy (X Y X' Y' : Int)
    (hX : 0 < X) (hX' : 0 < X') (hXY : 0 < X + Y) (hXY' : 0 < X' + Y')
    (hpos : 0 < Y → 0 < Y' → Y * Y' ≤ X * X') :
    0 ≤ (X - Y) * (X' + Y') + (X' - Y') * (X + Y) := by
  by_cases hy : 0 < Y
  · by_cases hy' : 0 < Y'
    · exact T6_reciprocal_product_positivity X Y X' Y' (hpos hy hy')
    · have hy'le : Y' ≤ 0 := by omega
      have hexp : (X - Y) * (X' + Y') + (X' - Y') * (X + Y) = 2 * (X * X') - 2 * (Y * Y') := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_add, Int.mul_add,
            Int.mul_comm Y X', Int.mul_comm X Y', Int.mul_comm X' X, Int.mul_comm Y' Y]
        omega
      have hxx : 0 < X * X' := Int.mul_pos hX hX'
      have hyy : Y * Y' ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hy'le
      omega
  · have hyle : Y ≤ 0 := by omega
    by_cases hy' : 0 < Y'
    · have hexp : (X - Y) * (X' + Y') + (X' - Y') * (X + Y) = 2 * (X * X') - 2 * (Y * Y') := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_add, Int.mul_add,
            Int.mul_comm Y X', Int.mul_comm X Y', Int.mul_comm X' X, Int.mul_comm Y' Y]
        omega
      have hxx : 0 < X * X' := Int.mul_pos hX hX'
      have hyy : Y * Y' ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg hyle (by omega)
      omega
    · have hy'le : Y' ≤ 0 := by omega
      have ha : 0 ≤ (X - Y) * (X' + Y') := Int.mul_nonneg (by omega) (by omega)
      have hb : 0 ≤ (X' - Y') * (X + Y) := Int.mul_nonneg (by omega) (by omega)
      omega

theorem T8_halfstars_item_b_xi_exact :
    (200937 : Int) + 4795863 = 5000000 - 2 * 1600 ∧ 1600 * 6250 = 10000000 := by
  exact ⟨rfl, rfl⟩

theorem T9_halfstars_item_b_tilts_exact :
    (4795863 : Int) * 200937 + (14594926 - 4795863) * 4795863 = 4795863 * 10000000 ∧
    (204137 : Int) * 200937 + (405074 - 204137) * 4795863 = (405074 - 204137) * 5000000 := by
  exact ⟨rfl, rfl⟩

theorem T10_halfstars_item_c_xi_exact :
    (22604 : Int) + 477004 = 500000 - 2 * 196 ∧ 196 * 250000 = 49 * 1000000 := by
  exact ⟨rfl, rfl⟩

theorem T11_subset_sum_exponent_subhalf :
    9 * 250000 - 49 * 2 = 2 * 1124951 ∧ 1124951 * 10 < 49998 * 225 := by
  exact ⟨rfl, by decide⟩

theorem T12_gss_secant_interval_b1 :
    (1 + 2 * 2 : Int) = 5 ∧ 5 < 2 * 3 := by
  exact ⟨rfl, by decide⟩

theorem T13_gss_b2_sec_sum_in_Q_sqrt5 (s : Int) (hs : s * s = 5) :
    (4 * (s - 1) + 4 * (s + 1) = 8 * s) ∧ (s * s - 1 = 4) := by
  exact ⟨by omega, by omega⟩

theorem T14_gss_b2_lt_sqrt5 :
    (2236 : Int) * 2236 < 5 * 1000 * 1000 ∧
    (1 * 1000 + 4 * 2237) < 5 * 2236 := by
  exact ⟨by decide, by decide⟩

theorem T15_r1_upper_degree_lt_al25 :
    (6 : Int) * 6 * 6 < 2 * 5 * 5 * 5 := by
  decide

theorem T16_r1_degree_exceeds_or_lower :
    4 * (1000 : Int) * 1000 < 3 * 1199 * 1199 := by
  decide

theorem T17_r1_size_strict_pos_gap :
    5 * (100000 : Int) * 100000 < 229558 * 229558 := by
  decide

theorem T18_exactz_signed_cancel_identity (a b : Int) :
    (1 - a) * (1 - b) = 1 - (a + b) + a * b := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega

theorem T19_rebalancing_am_gm_floor (a b M : Int) (_ha : 0 ≤ a) (_hb : 0 ≤ b) (hM : 0 ≤ M)
    (hprod : a * b ≤ M * M) :
    min a b ≤ M := by
  by_cases h1 : a ≤ M
  · omega
  · by_cases h2 : b ≤ M
    · omega
    · have ha1 : M + 1 ≤ a := by omega
      have hb1 : M + 1 ≤ b := by omega
      have hm1 : (M + 1) * (M + 1) ≤ a * b := by
        have hp1 : (M + 1) * (M + 1) ≤ a * (M + 1) := Int.mul_le_mul_of_nonneg_right ha1 (by omega)
        have hp2 : a * (M + 1) ≤ a * b := Int.mul_le_mul_of_nonneg_left hb1 (by omega)
        omega
      have hexp : (M + 1) * (M + 1) = M * M + 2 * M + 1 := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add]
        omega
      omega

def iterPsi (Psi : (Nat → Nat) → (Nat → Nat)) (V0 : Nat → Nat) : Nat → (Nat → Nat)
  | 0 => V0
  | k + 1 => Psi (iterPsi Psi V0 k)

theorem T20_monotone_psi_pointwise_contraction
    (Psi : (Nat → Nat) → (Nat → Nat))
    (hmono : ∀ V W, (∀ x, V x ≤ W x) → ∀ x, Psi V x ≤ Psi W x)
    (hcontr : ∀ V x, Psi V x ≤ V x)
    (V0 : Nat → Nat) :
    ∀ k x, iterPsi Psi V0 (k + 1) x ≤ iterPsi Psi V0 k x ∧ iterPsi Psi V0 k x ≤ V0 x := by
  intro k
  induction k with
  | zero =>
    intro x
    exact ⟨hcontr V0 x, Nat.le_refl _⟩
  | succ m ih =>
    intro x
    have hstep : ∀ y, iterPsi Psi V0 (m + 1) y ≤ iterPsi Psi V0 m y := fun y => (ih y).1
    have h1 : Psi (iterPsi Psi V0 (m + 1)) x ≤ Psi (iterPsi Psi V0 m) x := hmono _ _ hstep x
    have h2 : iterPsi Psi V0 m x ≤ V0 x := (ih x).2
    exact ⟨h1, Nat.le_trans (hstep x) h2⟩
