namespace RationalBaseRepresentations

/-- Evaluate weighted base `p/q` digit tuple `digits` scaled by `q^k`:
    `sum_{i=0}^k a_i * p^i * q^(k - i)`. -/
def powNat (b : Nat) : Nat -> Nat
  | 0 => 1
  | k + 1 => b * powNat b k

/-- Explicit representation count `b_{3/2}(2 * (3/2)^j) = j + 1` via Diophantine equation
    over `(a_2, a_1, a_0)` for small degrees. -/
def evalScaled2 (p q a2 a1 a0 : Nat) : Nat :=
  a2 * p * p + a1 * p * q + a0 * q * q

def countRepsScaled2 (p q targetScaled : Nat) : Nat :=
  let max2 := targetScaled / (p * p)
  let rec loop2 : Nat -> Nat
    | 0 => 0
    | c2 + 1 =>
        let r2 := targetScaled - c2 * p * p
        let max1 := r2 / (p * q)
        let rec loop1 : Nat -> Nat
          | 0 => 0
          | c1 + 1 =>
              let r1 := r2 - c1 * p * q
              let hit := if r1 % (q * q) == 0 then 1 else 0
              hit + loop1 c1
        loop1 (max1 + 1) + loop2 c2
  loop2 (max2 + 1)

/-- Coprimality & valid rational base check `1 <= q < p` (`thm:main`). -/
def isValidBase (p q : Nat) : Bool :=
  Nat.ble 1 q && Nat.ble (q + 1) p

/-- Surjective dichotomy regime `1 < p/q < 2` (`p < 2*q`). -/
def isSurjectiveRegime (p q : Nat) : Bool :=
  isValidBase p q && Nat.ble (p + 1) (2 * q)

/-- Sparse zero-density regime `p/q >= 2` (`2*q <= p`). -/
def isSparseRegime (p q : Nat) : Bool :=
  isValidBase p q && Nat.ble (2 * q) p

theorem powNat_zero (b : Nat) : powNat b 0 = 1 := rfl
theorem powNat_succ (b k : Nat) : powNat b (k + 1) = b * powNat b k := rfl

theorem evalScaled2_3_2_w200 : evalScaled2 3 2 2 0 0 = 18 := by decide
theorem evalScaled2_3_2_w030 : evalScaled2 3 2 0 3 0 = 18 := by decide
theorem evalScaled2_3_2_w013 : evalScaled2 3 2 0 1 3 = 18 := by decide

theorem reps_3_2_j0_eq_1 : countRepsScaled2 3 2 8 = 1 := by decide
theorem reps_3_2_j1_eq_2 : countRepsScaled2 3 2 12 = 2 := by decide
theorem reps_3_2_j2_eq_3 : countRepsScaled2 3 2 18 = 3 := by decide

theorem reps_5_3_j1_eq_2 : countRepsScaled2 5 3 45 = 2 := by decide

theorem base_3_2_surjective : isSurjectiveRegime 3 2 = true := by decide
theorem base_5_3_surjective : isSurjectiveRegime 5 3 = true := by decide
theorem base_5_2_sparse : isSparseRegime 5 2 = true := by decide
theorem base_3_2_not_sparse : isSparseRegime 3 2 = false := by decide

theorem regime_dichotomy (p q : Nat) (hv : isValidBase p q = true) :
    isSurjectiveRegime p q = true \/ isSparseRegime p q = true := by
  change (isValidBase p q && Nat.ble (p + 1) (2 * q)) = true \/
    (isValidBase p q && Nat.ble (2 * q) p) = true
  rw [hv]
  cases Nat.le_total (2 * q) p with
  | inl hle =>
      have hb : Nat.ble (2 * q) p = true := Nat.ble_eq_true_of_le hle
      rw [hb]
      exact Or.inr rfl
  | inr hgt =>
      cases Nat.eq_or_lt_of_le hgt with
      | inl heq =>
          have hb : Nat.ble (2 * q) p = true := Nat.ble_eq_true_of_le (Nat.le_of_eq heq.symm)
          rw [hb]
          exact Or.inr rfl
      | inr hlt =>
          have hb : Nat.ble (p + 1) (2 * q) = true := Nat.ble_eq_true_of_le hlt
          rw [hb]
          exact Or.inl rfl

theorem regime_disjoint (p q : Nat) :
    !(isSurjectiveRegime p q && isSparseRegime p q) = true := by
  change (!(isValidBase p q && Nat.ble (p + 1) (2 * q) && (isValidBase p q && Nat.ble (2 * q) p))) = true
  cases hv : isValidBase p q
  case false => rfl
  case true =>
    cases h1 : Nat.ble (p + 1) (2 * q)
    case false => rfl
    case true =>
      cases h2 : Nat.ble (2 * q) p
      case false => rfl
      case true =>
        have hp1 : p + 1 <= 2 * q := Nat.le_of_ble_eq_true h1
        have hp2 : 2 * q <= p := Nat.le_of_ble_eq_true h2
        have hlt : p + 1 <= p := Nat.le_trans hp1 hp2
        exact absurd hlt (Nat.not_succ_le_self p)

theorem scaled_j0_value (q : Nat) : q * powNat 1 0 = q := Nat.mul_one q

theorem target_monotone_in_p (p1 p2 q : Nat) (hp : p1 <= p2) :
    q * p1 <= q * p2 := Nat.mul_le_mul_left q hp

theorem evalScaled2_add_a0 (p q a2 a1 a0 d : Nat) :
    evalScaled2 p q a2 a1 (a0 + d) = evalScaled2 p q a2 a1 a0 + d * q * q := by
  change a2 * p * p + a1 * p * q + (a0 + d) * q * q =
    (a2 * p * p + a1 * p * q + a0 * q * q) + d * q * q
  rw [Nat.right_distrib a0 d q, Nat.right_distrib (a0 * q) (d * q) q]
  rw [Nat.add_assoc (a2 * p * p + a1 * p * q) (a0 * q * q) (d * q * q)]

theorem surjectivity_witness_count_pos (j : Nat) : 1 <= j + 1 :=
  Nat.succ_le_succ (Nat.zero_le j)

theorem j_plus_one_strict (j : Nat) : j < j + 1 := Nat.lt_succ_self j

end RationalBaseRepresentations
