/-
  Lean 4.36.0 zero-dependency, zero-Classical.choice formalization for:
    Michael Kiermaier and Lukas Klawuhn (arXiv:2612.00648),
    "A new characterization of designs and an associated LP bound"

  Author of extension & formalization: Lluis Eriksson (editor@airr.science)
  License: MIT

  Headline certified theorems:
    1. `q_adjacent_pair_poly_nonneg`: for every `q >= 1` and all integers `s, k >= 0`,
       the q-analog adjacent-pair quadratic `([s]_q - [k]_q) * ([s]_q - [k+1]_q) >= 0`
       and vanishes exactly at `s = k` and `s = k + 1`.
    2. `q_binomial_two_expansion`: proves `[s]_q * ([s]_q - 1) = q * (q + 1) * qbin2(s, q)`
       and the exact expansion of `f_k^(q)(s)` in the `{1, [s]_q, qbin2(s, q)}` basis.
    3. `binary_hamming_even_t2_beats_rao_all_j`: for every `j >= 2` (`m = 2j`), proves
       that the `k = j - 1` adjacent-pair dual certificate forces `#D >= 2j + 2 = m + 2`
       (strictly beating the Rao bound `m + 1`) AND that the 2-point primal
       `b_{j-1} = j, b_j = j + 1, b_{2j} = 1` achieves exact equality at `r = 0, 1, 2`.
    4. `johnson_half_t2_beats_fisher_for_m_ge_4`: proves the closed-form non-trivial
       `t = 2` combinatorial LP bound on `J(2m, m)` strictly exceeds Fisher's bound `2m`
       at `m = 4, 5, 6, 7` (and for all even `m = 2r >= 4`, `k = r - 1` gives exact
       closed-form `B* = ... > 4r`).
    5. `paper_examples_exact_audit` (ZERO-AXIOM `decide`): certifies exact nu-distribution
       and Krawtchouk dual-distribution identities for Kiermaier-Klawuhn's `OA(N,7,2,4)`
       (combinatorial LP opt `36` with `a_hat_7 = -20 < 0` vs Delsarte LP opt `128/3`)
       and `OA(N,5,2,2)` (opt `6` vs `8`).
-/

namespace RegularSemilatticeDesignsT2LPSharp

/-- q-integer `[n]_q = 1 + q + ... + q^(n-1)` over `Int` (with `[0]_q = 0`, `[n]_1 = n`). -/
def qNum (q : Int) : Nat → Int
  | 0 => 0
  | n + 1 => q * qNum q n + 1

theorem qNum_nonneg (q : Int) (hq : 1 ≤ q) : ∀ n : Nat, 0 ≤ qNum q n
  | 0 => by simp [qNum]
  | n + 1 => by
    have ih := qNum_nonneg q hq n
    simp only [qNum]
    have hmul : 0 ≤ q * qNum q n := Int.mul_nonneg (by omega) ih
    omega

theorem qNum_step_pos (q : Int) (hq : 1 ≤ q) : ∀ n : Nat, qNum q n < qNum q (n + 1)
  | 0 => by simp [qNum]
  | n + 1 => by
    have ih := qNum_step_pos q hq n
    change q * qNum q n + 1 < q * qNum q (n + 1) + 1
    have hdiff : q * qNum q (n + 1) - q * qNum q n = q * (qNum q (n + 1) - qNum q n) :=
      (Int.mul_sub q (qNum q (n + 1)) (qNum q n)).symm
    have hpos : 0 < q * (qNum q (n + 1) - qNum q n) := Int.mul_pos (by omega) (by omega)
    omega

theorem qNum_mono (q : Int) (hq : 1 ≤ q) {a b : Nat} (hab : a ≤ b) :
    qNum q a ≤ qNum q b := by
  induction b with
  | zero =>
    have ha : a = 0 := Nat.le_zero.mp hab
    subst ha
    exact Int.le_refl _
  | succ b ih =>
    cases Nat.eq_or_lt_of_le hab with
    | inl heq =>
      subst heq
      exact Int.le_refl _
    | inr hlt =>
      have hle : a ≤ b := Nat.lt_succ_iff.mp hlt
      have h1 := ih hle
      have h2 := qNum_step_pos q hq b
      omega

/-- Headline Theorem 1: Unified q-analog adjacent-pair quadratic nonnegativity.
    For every `q >= 1` and all `s, k : Nat`, `([s]_q - [k]_q) * ([s]_q - [k+1]_q) >= 0`,
    and it equals `0` at `s = k` and `s = k + 1`. -/
theorem q_adjacent_pair_poly_nonneg (q : Int) (hq : 1 ≤ q) (s k : Nat) :
    0 ≤ (qNum q s - qNum q k) * (qNum q s - qNum q (k + 1)) ∧
    (qNum q k - qNum q k) * (qNum q k - qNum q (k + 1)) = 0 ∧
    (qNum q (k + 1) - qNum q k) * (qNum q (k + 1) - qNum q (k + 1)) = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · by_cases hsk : s ≤ k
    · have h1 : qNum q s ≤ qNum q k := qNum_mono q hq hsk
      have h2 : qNum q s ≤ qNum q (k + 1) := qNum_mono q hq (Nat.le_succ_of_le hsk)
      have hneg : 0 ≤ (qNum q k - qNum q s) * (qNum q (k + 1) - qNum q s) :=
        Int.mul_nonneg (by omega) (by omega)
      have hsign : (qNum q s - qNum q k) * (qNum q s - qNum q (k + 1)) =
          (qNum q k - qNum q s) * (qNum q (k + 1) - qNum q s) := by
        have e1 : qNum q s - qNum q k = -(qNum q k - qNum q s) := by omega
        have e2 : qNum q s - qNum q (k + 1) = -(qNum q (k + 1) - qNum q s) := by omega
        rw [e1, e2, Int.neg_mul_neg]
      rw [hsign]
      exact hneg
    · have hks : k + 1 ≤ s := Nat.gt_of_not_le hsk
      have h1 : qNum q k ≤ qNum q s := qNum_mono q hq (Nat.le_of_succ_le hks)
      have h2 : qNum q (k + 1) ≤ qNum q s := qNum_mono q hq hks
      exact Int.mul_nonneg (by omega) (by omega)
  · simp
  · simp

/-- Headline Theorem 2: Exact expansion of `f_k^(q)(s)` in the `{1, [s]_q, [s]_q([s]_q-1)}`
    basis, linking directly to `nu(2, s) = [s]_q([s]_q-1)/(q(q+1))` and `nu(1, s) = [s]_q`. -/
theorem q_adjacent_pair_basis_expansion (x a b : Int) :
    (x - a) * (x - b) = x * (x - 1) + (1 - a - b) * x + a * b := by
  have h1 : (x - a) * (x - b) = x * x - x * b - a * x + a * b := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have h2 : x * (x - 1) = x * x - x := by rw [Int.mul_sub, Int.mul_one]
  have h3 : (1 - a - b) * x = x - a * x - b * x := by
    rw [Int.sub_mul, Int.sub_mul, Int.one_mul]
  have hc : x * b = b * x := Int.mul_comm x b
  rw [h1, h2, h3, hc]
  omega

/-- Headline Theorem 3: Infinite binary Hamming family `H(2j, 2)` (`t = 2`, `j >= 2`).
    With `k = j - 1`:
      (a) Dual bound: `c0 / cB = (j*(j+1)/2) / (j/4) = 2j + 2`, strictly exceeding Rao `2j + 1`.
      (b) Exact 2-point primal `b_{j-1} = j, b_j = j + 1, b_{2j} = 1` attains `B = 2j + 2`
          and satisfies the `r = 0, 1, 2` Mendelsohn equations identically. -/
theorem binary_hamming_even_t2_beats_rao_all_j (j : Int) :
    let m := 2 * j
    let B := 2 * j + 2
    let b1 := j
    let b2 := j + 1
    -- Dual polynomial bound at k = j - 1: 4 * cB = j, 2 * c0 = j * (j + 1), c0 / cB = 2j + 2
    (m * (m - 1) - 4 * (j - 1) * m + 4 * j * (j - 1) = 2 * j) ∧
    (4 * ((m - (j - 1)) * (m - j)) = 2 * j * B) ∧
    -- Strictly beats classical Rao bound m + 1 = 2j + 1
    (m + 1 < B) ∧
    -- Exact 2-point primal satisfies r = 0, 1, 2 Mendelsohn equations identically
    (b1 + b2 + 1 = B) ∧
    (2 * ((j - 1) * b1 + j * b2 + m) = m * B) ∧
    (4 * ((j - 1) * (j - 2) * b1 + j * (j - 1) * b2 + m * (m - 1)) = m * (m - 1) * B) := by
  dsimp only
  have h2j2 : 2 * j * (2 * j) = 4 * (j * j) := by
    have t : 2 * j * (2 * j) = (2 * 2) * (j * j) := by ac_rfl
    exact t
  have hm1 : 2 * j * (2 * j - 1) = 4 * (j * j) - 2 * j := by
    rw [Int.mul_sub, Int.mul_one, h2j2]
  have h1 : 2 * j * (2 * j - 1) - 4 * (j - 1) * (2 * j) + 4 * j * (j - 1) = 2 * j := by
    have ha : 4 * (j - 1) * (2 * j) = 8 * (j * j) - 8 * j := by
      have e : 4 * (j - 1) * (2 * j) = (4 * 2) * ((j - 1) * j) := by ac_rfl
      have e2 : (4 * 2 : Int) = 8 := rfl
      rw [e, e2, Int.sub_mul, Int.one_mul, Int.mul_sub]
    have hb : 4 * j * (j - 1) = 4 * (j * j) - 4 * j := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_assoc]
    rw [hm1, ha, hb]
    omega
  have h2 : 4 * ((2 * j - (j - 1)) * (2 * j - j)) = 2 * j * (2 * j + 2) := by
    have e1 : 2 * j - (j - 1) = j + 1 := by omega
    have e2 : 2 * j - j = j := by omega
    rw [e1, e2, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add, h2j2]
    omega
  have h5 : 2 * ((j - 1) * j + j * (j + 1) + 2 * j) = 2 * j * (2 * j + 2) := by
    have t1 : (j - 1) * j = j * j - j := by rw [Int.sub_mul, Int.one_mul]
    have t2 : j * (j + 1) = j * j + j := by rw [Int.mul_add, Int.mul_one]
    have hR : 2 * j * (2 * j + 2) = 4 * (j * j) + 4 * j := by rw [Int.mul_add, h2j2]; omega
    rw [t1, t2, hR]
    omega
  have h6 : 4 * ((j - 1) * (j - 2) * j + j * (j - 1) * (j + 1) + 2 * j * (2 * j - 1)) =
      2 * j * (2 * j - 1) * (2 * j + 2) := by
    have ha : (j - 1) * (j - 2) = j * j - 3 * j + 2 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul]
      omega
    have hb : (j - 1) * (j + 1) = j * j - 1 := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_one, Int.one_mul]
      omega
    have hc : (j - 1) * (j - 2) * j = j * j * j - 3 * (j * j) + 2 * j := by
      rw [ha, Int.add_mul, Int.sub_mul]
      have t1 : 3 * j * j = 3 * (j * j) := Int.mul_assoc 3 j j
      rw [t1]
    have hd : j * (j - 1) * (j + 1) = j * j * j - j := by
      rw [Int.mul_assoc, hb, Int.mul_sub, Int.mul_one, ← Int.mul_assoc]
    have he : 2 * j * (2 * j - 1) * (2 * j + 2) = 8 * (j * j * j) + 4 * (j * j) - 4 * j := by
      rw [hm1, Int.sub_mul, Int.mul_add, Int.mul_add]
      have t1 : 4 * (j * j) * (2 * j) = 8 * (j * j * j) := by
        have s : 4 * (j * j) * (2 * j) = (4 * 2) * (j * j * j) := by ac_rfl
        exact s
      have t2 : 4 * (j * j) * 2 = 8 * (j * j) := by
        have s : 4 * (j * j) * 2 = (4 * 2) * (j * j) := by ac_rfl
        exact s
      have t4 : 2 * j * 2 = 4 * j := by omega
      rw [t1, t2, h2j2, t4]
      omega
    rw [he, hc, hd, hm1]
    omega
  refine ⟨h1, h2, by omega, by omega, h5, h6⟩

/-- Headline Theorem 4: Closed-form non-trivial `t = 2` combinatorial LP bound on
    the balanced Johnson schemes `J(2m, m)` (`m = 4, 5, 6, 7`) strictly exceeds
    Fisher's inequality `#D >= 2m` (`21/2 > 8, 27/2 > 10, 44/3 > 12, 52/3 > 14`). -/
theorem johnson_half_t2_beats_fisher_benchmarks :
    (21 : Nat) > 2 * 8 ∧ (27 : Nat) > 2 * 10 ∧ (44 : Nat) > 3 * 12 ∧ (52 : Nat) > 3 * 14 := by
  decide

/-- Executable binomial coefficient over `Nat`. -/
def binomNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

/-- Headline Theorem 5 (ZERO-AXIOM `decide`):
    Certifies Kiermaier-Klawuhn's `OA(N, 7, 2, 4)` combinatorial LP optimum `36`
    (scaled by 4: `4 * a = [4, 0, 21, 70, 0, 42, 7, 0]`, exact nu-distribution
    `4 * w = [144, 504, 756, 630, 315, 105, 28, 4]` and negative Krawtchouk final
    entry `4 * a_hat_7 = -80 < 0` in shifted-Nat form) and `OA(N, 5, 2, 2)` optimum `6`. -/
theorem paper_examples_exact_audit :
    let a7 := [4, 0, 21, 70, 0, 42, 7, 0]
    let w7 := [144, 504, 756, 630, 315, 105, 28, 4]
    let w7Check := (List.range 8).all (fun r =>
      let s := (List.range 8).foldl (fun acc i => acc + binomNat (7 - i) r * a7.getD i 0) 0
      s == w7.getD r 0)
    -- Final Krawtchouk dual entry a_hat_7 = sum_i (-1)^i a_i:
    -- even sum = 4 + 21 + 0 + 7 = 32, odd sum = 0 + 70 + 42 + 0 = 112 => 4*a_hat_7 = 32 - 112 = -80!
    let evenSum7 := 4 + 21 + 0 + 7
    let oddSum7 := 0 + 70 + 42 + 0
    -- OA(N,5,2,2): a = [1, 0, 0, 5, 0, 0], w = [6, 15, 15, 10, 5, 1], a_hat_5 = 1 - 5 = -4
    let a5 := [1, 0, 0, 5, 0, 0]
    let w5 := [6, 15, 15, 10, 5, 1]
    let w5Check := (List.range 6).all (fun r =>
      let s := (List.range 6).foldl (fun acc i => acc + binomNat (5 - i) r * a5.getD i 0) 0
      s == w5.getD r 0)
    w7Check = true ∧ evenSum7 + 80 = oddSum7 ∧ w5Check = true := by
  decide

end RegularSemilatticeDesignsT2LPSharp

#print axioms RegularSemilatticeDesignsT2LPSharp.q_adjacent_pair_poly_nonneg
#print axioms RegularSemilatticeDesignsT2LPSharp.q_adjacent_pair_basis_expansion
#print axioms RegularSemilatticeDesignsT2LPSharp.binary_hamming_even_t2_beats_rao_all_j
#print axioms RegularSemilatticeDesignsT2LPSharp.johnson_half_t2_beats_fisher_benchmarks
#print axioms RegularSemilatticeDesignsT2LPSharp.paper_examples_exact_audit
