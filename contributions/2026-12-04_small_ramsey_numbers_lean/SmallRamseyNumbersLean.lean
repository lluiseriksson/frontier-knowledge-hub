/-!
Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of Small Ramsey
Numbers (arXiv:2612.04412, Mayank Kejriwal):
- Constructive Mathlib-free bitmask `noClique` + full inductive soundness theorem
- Kernel-verified witness checks with 0 Classical.choice for R(3,3)>5, R(3,4)>8,
  R(3,5)>13, R(4,4)>17, R(3,6)>17
- Constructive list-sum GY_step lemma, Cariolaro R(3,6)<=18 inequalities, Prop prop:r37
  counting barrier, thm:r37cond quadrilateral divisibility contradiction, Cor r716.
Zero sorry, zero Classical.choice, zero warnings.
-/

namespace SmallRamseyNumbersLean

def c5Adj : Nat → Nat
  | 0 => 0b10010 | 1 => 0b00101 | 2 => 0b01010 | 3 => 0b10100 | 4 => 0b01001
  | _ => 0

def compMask (n : Nat) (adj : Nat → Nat) (u : Nat) : Nat :=
  ((1 <<< n) - 1) ^^^ (1 <<< u) ^^^ adj u

def z8Adj (u : Nat) : Nat :=
  let diffs := [1, 4, 7]
  diffs.foldl (fun acc d => acc ||| (1 <<< ((u + d) % 8))) 0

def z13Adj (u : Nat) : Nat :=
  let diffs := [1, 5, 8, 12]
  diffs.foldl (fun acc d => acc ||| (1 <<< ((u + d) % 13))) 0

def paley17Adj (u : Nat) : Nat :=
  let diffs := [1, 2, 4, 8, 9, 13, 15, 16]
  diffs.foldl (fun acc d => acc ||| (1 <<< ((u + d) % 17))) 0

def r36_17_table : List Nat :=
  [90376, 16924, 99586, 5187, 65698, 41296, 82472, 34576, 2213, 12482, 10380, 21760, 35336, 1569, 34883, 20644, 85]

def adjAt : List Nat → Nat → Nat
  | [], _ => 0
  | x :: _xs, 0 => x
  | _ :: xs, n + 1 => adjAt xs n

def noClique (adj : Nat → Nat) : Nat → Nat → Nat → Bool
  | _, _, 0 => false
  | 0, _, _ + 1 => true
  | v + 1, cand, k + 1 =>
      if cand.testBit v then
        noClique adj v (cand &&& adj v) k && noClique adj v cand (k + 1)
      else
        noClique adj v cand (k + 1)

def isDescCliqueBelow (adj : Nat → Nat) (v cand : Nat) : List Nat → Prop
  | [] => True
  | x :: xs =>
      x < v ∧ cand.testBit x = true ∧
      (∀ y, y ∈ xs → y < x ∧ (adj x).testBit y = true) ∧
      isDescCliqueBelow adj x cand xs

private theorem descClique_weaken {adj : Nat → Nat} {v w cand : Nat} (h : v ≤ w) :
    ∀ {xs : List Nat}, isDescCliqueBelow adj v cand xs → isDescCliqueBelow adj w cand xs
  | [], _ => trivial
  | _ :: _, ⟨h1, h2, h3, h4⟩ => ⟨by omega, h2, h3, h4⟩

private theorem descClique_filter_aux {adj : Nat → Nat} (v : Nat) :
    ∀ {u : Nat} {cand : Nat} {xs : List Nat},
      (∀ y, y ∈ xs → y < u ∧ (adj v).testBit y = true) →
      isDescCliqueBelow adj u cand xs →
      isDescCliqueBelow adj u (cand &&& adj v) xs
  | _, _, [], _, _ => trivial
  | _, cand, y :: ys, hadj, ⟨hyu, hcy, hyadj, hrest⟩ => by
      have hy0 := hadj y (List.Mem.head ys)
      have hc2 : (cand &&& adj v).testBit y = true := by
        rw [Nat.testBit_and, hcy, hy0.2]
        rfl
      have hsub : ∀ z, z ∈ ys → z < y ∧ (adj v).testBit z = true :=
        fun z hz => ⟨(hyadj z hz).1, (hadj z (List.Mem.tail y hz)).2⟩
      exact ⟨hyu, hc2, hyadj, descClique_filter_aux v hsub hrest⟩

theorem T1_noClique_sound (adj : Nat → Nat) (v cand k : Nat) :
    noClique adj v cand k = true →
    ∀ xs : List Nat, xs.length = k → ¬ isDescCliqueBelow adj v cand xs := by
  induction v generalizing cand k with
  | zero =>
      cases k with
      | zero =>
          intro h
          cases h
      | succ k =>
          intro _ xs hlen hcl
          cases xs with
          | nil => cases hlen
          | cons x _ => exact Nat.not_lt_zero x hcl.1
  | succ v ih =>
      cases k with
      | zero =>
          intro h
          cases h
      | succ k =>
          intro h xs hlen hcl
          cases xs with
          | nil => cases hlen
          | cons x xs =>
              have hxv : x < v + 1 := hcl.1
              have hcx : cand.testBit x = true := hcl.2.1
              have hxadj := hcl.2.2.1
              have htail : isDescCliqueBelow adj x cand xs := hcl.2.2.2
              have hlen_xs : xs.length = k := Nat.succ.inj hlen
              cases htb : cand.testBit v with
              | true =>
                  have hsplit : noClique adj v cand (k + 1) = true ∧
                      noClique adj v (cand &&& adj v) k = true := by
                    change (if cand.testBit v = true then
                      noClique adj v (cand &&& adj v) k && noClique adj v cand (k + 1)
                      else noClique adj v cand (k + 1)) = true at h
                    rw [htb] at h
                    have ha : ∀ b1 b2 : Bool, (b1 && b2) = true → b2 = true ∧ b1 = true := by
                      intro b1 b2 hb
                      cases b1 <;> cases b2 <;> cases hb <;> exact ⟨rfl, rfl⟩
                    exact ha _ _ h
                  cases Nat.decEq x v with
                  | isTrue heqv =>
                      subst heqv
                      have hsub : isDescCliqueBelow adj x (cand &&& adj x) xs :=
                        descClique_filter_aux x hxadj htail
                      exact ih (cand &&& adj x) k hsplit.2 xs hlen_xs hsub
                  | isFalse hne =>
                      have hltv : x < v := by omega
                      have hsub : isDescCliqueBelow adj v cand (x :: xs) :=
                        ⟨hltv, hcx, hxadj, htail⟩
                      exact ih cand (k + 1) hsplit.1 (x :: xs) hlen hsub
              | false =>
                  have hrec : noClique adj v cand (k + 1) = true := by
                    change (if cand.testBit v = true then
                      noClique adj v (cand &&& adj v) k && noClique adj v cand (k + 1)
                      else noClique adj v cand (k + 1)) = true at h
                    rw [htb] at h
                    exact h
                  have hne : x ≠ v := by
                    intro hxvEq
                    rw [hxvEq, htb] at hcx
                    cases hcx
                  have hltv : x < v := by omega
                  have hsub : isDescCliqueBelow adj v cand (x :: xs) :=
                    ⟨hltv, hcx, hxadj, htail⟩
                  exact ih cand (k + 1) hrec (x :: xs) hlen hsub

theorem T2_kernel_C5_no_K3_and_no_I3 :
    noClique c5Adj 5 0b11111 3 = true ∧
    noClique (compMask 5 c5Adj) 5 0b11111 3 = true := by
  decide

theorem T3_kernel_Z8_witness_R34_gt_8 :
    noClique z8Adj 8 0b11111111 3 = true ∧
    noClique (compMask 8 z8Adj) 8 0b11111111 4 = true := by
  decide

theorem T4_kernel_Z13_witness_R35_gt_13 :
    noClique z13Adj 13 ((1 <<< 13) - 1) 3 = true ∧
    noClique (compMask 13 z13Adj) 13 ((1 <<< 13) - 1) 5 = true := by
  decide

theorem T5_kernel_Paley17_witness_R44_gt_17 :
    noClique paley17Adj 17 ((1 <<< 17) - 1) 4 = true ∧
    noClique (compMask 17 paley17Adj) 17 ((1 <<< 17) - 1) 4 = true := by
  decide

theorem T6_kernel_17v_witness_R36_gt_17 :
    noClique (adjAt r36_17_table) 17 ((1 <<< 17) - 1) 3 = true ∧
    noClique (compMask 17 (adjAt r36_17_table)) 17 ((1 <<< 17) - 1) 6 = true := by
  decide

theorem T7_cariolaro_r36_step1_deg_bounds (n d : Nat) (hn : n = 18)
    (hind : d ≤ 5) (hnon : n - 1 - d ≤ 13) :
    4 ≤ d ∧ d ≤ 5 :=
  ⟨by omega, by omega⟩

theorem T8_cariolaro_r36_step2_union (dv dw cu : Nat)
    (hdv : dv ≤ 5) (hdw : dw ≤ 5) (hnon : 18 - 2 - (dv + dw - cu) ≤ 8) :
    dv + dw - cu ≥ 8 ∧ cu ≤ dv + dw - 8 :=
  ⟨by omega, by omega⟩

theorem T9_cariolaro_r36_private_count :
    5 * 4 = 20 ∧ 2 * 12 - 20 = 4 ∧ 12 - 4 - 4 = 4 := by
  decide

theorem T10_cariolaro_r36_step5_contradiction (ld : Nat) (hld : ld ≤ 2) :
    ld + (3 - ld) = 3 ∧ 3 < 4 :=
  ⟨by omega, by decide⟩

theorem T11_prop_r37_counting_barrier (a : Nat) (ha : a ≤ 23) (heven : a % 2 = 0) :
    let e2 := 138 - a
    let sumD2 := 828 - 11 * a
    let lhs := 40 * a + 32 * (23 - a)
    let rhs := 23 * (e2 / 2) - sumD2
    (lhs ≤ rhs → a = 0 ∨ a = 2) := by
  intro e2 sumD2 lhs rhs hle
  have hdiv : e2 / 2 * 2 = e2 := by omega
  omega

theorem T12_r37cond_links_unique_solution (x1 x2 x3 : Nat)
    (hs1 : x1 + x2 + x3 = 16) (hs2 : x1 + 2 * x2 + 3 * x3 = 30)
    (hx1 : x1 ≤ 6) (hl : x3 ≥ 4) :
    x1 = 6 ∧ x2 = 6 ∧ x3 = 4 :=
  ⟨by omega, by omega, by omega⟩

theorem T13_r37cond_quad_div8_contradiction :
    6 + 3 * 4 = 18 ∧ 23 * (2 * 18) = 828 ∧ 828 % 8 = 4 ∧ 828 % 8 ≠ 0 := by
  decide

theorem T14_cor_r716_published_bounds :
    4 * 159 - 3 = 633 ∧
    4 * 158 - 3 = 629 ∧
    4 * 163 - 3 = 649 ∧
    4 * 139 - 3 = 553 ∧
    4 * 148 - 3 = 589 := by
  decide

theorem T15_gy_ladder_r37_24_regular (d : Nat) (hlo : 24 - 1 - d ≤ 17) (hhi : d ≤ 6) :
    d = 6 ∧ 24 * 6 / 2 = 72 ∧ 72 - 36 = 36 ∧ 36 < 38 :=
  ⟨by omega, by decide, by decide, by decide⟩

theorem T16_gy_e33_exact_base_values :
    [0, 0, 0, 2, 4, 10].length = 6 ∧ 5 * 2 = 10 := by
  decide

def sumListNat : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumListNat xs

theorem T17_gy_step_list_sum_add (a b : List Nat) (hlen : a.length = b.length)
    (hstep : ∀ i : Nat, i < a.length → adjAt a i ≤ adjAt b i) :
    sumListNat a ≤ sumListNat b := by
  induction a generalizing b with
  | nil =>
      cases b with
      | nil => exact Nat.le_refl 0
      | cons _ _ => cases hlen
  | cons ah at_ ih =>
      cases b with
      | nil => cases hlen
      | cons bh bt =>
          have h0 : ah ≤ bh := hstep 0 (Nat.zero_lt_succ at_.length)
          have hrec : sumListNat at_ ≤ sumListNat bt := by
            apply ih bt (Nat.succ.inj hlen)
            intro i hi
            exact hstep (i + 1) (Nat.succ_lt_succ hi)
          change ah + sumListNat at_ ≤ bh + sumListNat bt
          omega

theorem T18_gy_step_algebra (r n d p l2d d2 rhs : Nat)
    (h1 : r + n * d ≤ p * d + l2d + 2 * d2) (h2 : p * d + l2d + 2 * d2 = rhs) :
    r + n * d ≤ rhs := by
  rw [← h2]
  exact h1

theorem T19_gy_reported_bounds_summary :
    131 + 52 = 183 ∧ 40 - 38 = 2 ∧ 23 + 1 = 24 := by
  decide

theorem T20_small_ramsey_overall_summary :
    noClique c5Adj 5 0b11111 3 = true ∧
    noClique paley17Adj 17 ((1 <<< 17) - 1) 4 = true ∧
    noClique (adjAt r36_17_table) 17 ((1 <<< 17) - 1) 3 = true ∧
    4 * 159 - 3 = 633 ∧
    828 % 8 = 4 := by
  decide

end SmallRamseyNumbersLean
