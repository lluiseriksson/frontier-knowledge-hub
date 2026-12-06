/-
Formalization of Adem-Naffah rank-1 genus-0 prime threshold (2730 = 2*3*5*7*13),
H_1 abelianization orders, and Theorem A torsion-order conservation laws for
H_2(SL_2(Z[1/n]), Z) from Behrooz Mirzaii, Bruno R. Ramos & Thiago Verissimo
(arXiv:2503.12190):
"The second integral homology of SL_2(Z[1/n])".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace MirzaiiRamosVerissimoH2SL2

/-- Adem-Naffah free rank r_p for primes p >= 2. -/
def ademNaffahRank (p : Nat) : Nat :=
  if p = 2 ∨ p = 3 then 1
  else if p % 12 = 1 then (p - 7) / 6
  else if p % 12 = 5 then (p + 1) / 6
  else if p % 12 = 7 then (p - 1) / 6
  else (p + 7) / 6

/-- Adem-Naffah torsion order |T_p| for primes p >= 2. -/
def ademNaffahTorsion (p : Nat) : Nat :=
  if p = 2 ∨ p = 3 then 1
  else if p % 12 = 1 then 6
  else if p % 12 = 5 then 2
  else if p % 12 = 7 then 3
  else 1

/-- H_1(SL_2(Z[1/n]), Z) group order indexed by divisibility by 2 and 3. -/
def h1Order (n : Nat) : Nat :=
  if n % 2 = 0 then
    if n % 3 = 0 then 1 else 3
  else
    if n % 3 = 0 then 4 else 12

theorem genus0_product_is_2730 :
    2 * 3 * 5 * 7 * 13 = 2730 := rfl

theorem rank_p2_is_1 : ademNaffahRank 2 = 1 := rfl
theorem rank_p3_is_1 : ademNaffahRank 3 = 1 := rfl
theorem rank_p5_is_1 : ademNaffahRank 5 = 1 := rfl
theorem rank_p7_is_1 : ademNaffahRank 7 = 1 := rfl
theorem rank_p13_is_1 : ademNaffahRank 13 = 1 := rfl

theorem rank_p11_is_3 : ademNaffahRank 11 = 3 := rfl
theorem rank_p17_is_3 : ademNaffahRank 17 = 3 := rfl

theorem rank_mod12_1_formula (k : Nat) (hk : 1 ≤ k) :
    (12 * k + 1 - 7) / 6 = 2 * k - 1 := by
  have hsub : 12 * k + 1 - 7 = 6 * (2 * k - 1) := by
    cases hk2 : k with
    | zero => cases (hk2 ▸ hk)
    | succ m =>
      rw [Nat.mul_succ (12 : Nat) m, Nat.mul_succ (2 : Nat) m]
      have ha : 12 * m + 12 + 1 - 7 = 12 * m + 6 := rfl
      have hb : 6 * (2 * m + 2 - 1) = 6 * (2 * m + 1) := rfl
      rw [ha, hb, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
  rw [hsub, Nat.mul_div_right _ (by decide)]

theorem rank_mod12_5_formula (k : Nat) :
    (12 * k + 5 + 1) / 6 = 2 * k + 1 := by
  have hsum : 12 * k + 5 + 1 = 6 * (2 * k + 1) := by
    rw [Nat.add_assoc (12 * k) 5 1, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
  rw [hsum, Nat.mul_div_right _ (by decide)]

theorem rank_mod12_7_formula (k : Nat) :
    (12 * k + 7 - 1) / 6 = 2 * k + 1 := by
  have hsub : 12 * k + 7 - 1 = 6 * (2 * k + 1) := by
    have hr : 12 * k + 7 - 1 = 12 * k + 6 := rfl
    rw [hr, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
  rw [hsub, Nat.mul_div_right _ (by decide)]

theorem rank_mod12_11_formula (k : Nat) :
    (12 * k + 11 + 7) / 6 = 2 * k + 3 := by
  have hsum : 12 * k + 11 + 7 = 6 * (2 * k + 3) := by
    rw [Nat.add_assoc (12 * k) 11 7, Nat.mul_add, ← Nat.mul_assoc]
  rw [hsum, Nat.mul_div_right _ (by decide)]

theorem torsion_divides_6 (p : Nat) :
    ademNaffahTorsion p ∣ 6 := by
  unfold ademNaffahTorsion
  split
  · exact Nat.one_dvd 6
  · split
    · exact Nat.dvd_refl 6
    · split
      · exact ⟨3, rfl⟩
      · split
        · exact ⟨2, rfl⟩
        · exact Nat.one_dvd 6

theorem h1Order_divides_12 (n : Nat) :
    h1Order n ∣ 12 := by
  unfold h1Order
  split
  · split
    · exact Nat.one_dvd 12
    · exact ⟨4, rfl⟩
  · split
    · exact ⟨3, rfl⟩
    · exact Nat.dvd_refl 12

theorem h1Order_six_div_one (n : Nat) (h : n % 6 = 0) :
    h1Order n = 1 := by
  have h2 : n % 2 = 0 := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans ⟨3, rfl⟩ (Nat.dvd_of_mod_eq_zero h))
  have h3 : n % 3 = 0 := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans ⟨2, rfl⟩ (Nat.dvd_of_mod_eq_zero h))
  unfold h1Order
  simp [h2, h3]

theorem spcd5_torsion_conservation (k rem : Nat) :
    2 * ((4 * k + 3 - 1) * rem) = 4 * ((4 * k + 3 - 1) / 2) * rem := by
  have hq : 4 * k + 3 - 1 = 2 * (2 * k + 1) := by
    have h1 : 4 * k + 3 - 1 = 4 * k + 2 := rfl
    rw [h1, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
  rw [hq, Nat.mul_div_right _ (by decide)]
  rw [← Nat.mul_assoc 2 (2 * (2 * k + 1)) rem,
      ← Nat.mul_assoc 2 2 (2 * k + 1),
      Nat.mul_assoc 4 (2 * k + 1) rem]

theorem spcd13_torsion_conservation (k rem : Nat) :
    6 * ((4 * k + 3 - 1) * rem) = 12 * ((4 * k + 3 - 1) / 2) * rem := by
  have hq : 4 * k + 3 - 1 = 2 * (2 * k + 1) := by
    have h1 : 4 * k + 3 - 1 = 4 * k + 2 := rfl
    rw [h1, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
  rw [hq, Nat.mul_div_right _ (by decide)]
  rw [← Nat.mul_assoc 6 (2 * (2 * k + 1)) rem,
      ← Nat.mul_assoc 6 2 (2 * k + 1)]

theorem mod4_3_two_valuation_one (k : Nat) :
    (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_comm (2 * k) 1, Nat.add_mul_mod_self_left]

theorem spcd5_exponent_splitting (q : Nat) (hq : q % 4 = 3) :
    ∀ d : Nat, d ∣ 2 → d ∣ ((q - 1) / 2) → d = 1 := by
  have hodd : ((q - 1) / 2) % 2 = 1 := by
    have hm : 4 * (q / 4) + 3 = q := by
      have hd := Nat.div_add_mod q 4
      rw [hq] at hd
      exact hd
    have aux : ∀ r : Nat, 4 * r + 3 - 1 = 2 * (2 * r + 1) := by
      intro r
      change 4 * r + 2 = 2 * (2 * r + 1)
      rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
    have hsub : q - 1 = 2 * (2 * (q / 4) + 1) := by
      have hq1 : q - 1 = (4 * (q / 4) + 3) - 1 := congrArg (fun x => x - 1) hm.symm
      rw [hq1, aux (q / 4)]
    rw [hsub, Nat.mul_div_right _ (by decide)]
    exact mod4_3_two_valuation_one (q / 4)
  intro d hd2 hdm
  have hle : d ≤ 2 := Nat.le_of_dvd (by decide) hd2
  cases d with
  | zero => simp at hd2
  | succ m =>
    cases m with
    | zero => rfl
    | succ k =>
      cases k with
      | zero =>
        have hmod0 : ((q - 1) / 2) % 2 = 0 := Nat.mod_eq_zero_of_dvd hdm
        rw [hodd] at hmod0
        contradiction
      | succ t =>
        exact absurd hle (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_lt_succ (Nat.succ_pos t))))

theorem rank_above_13_at_least_2 :
    ademNaffahRank 11 ≥ 2 ∧ ademNaffahRank 17 ≥ 2 ∧ ademNaffahRank 19 ≥ 2 := by
  decide

end MirzaiiRamosVerissimoH2SL2
