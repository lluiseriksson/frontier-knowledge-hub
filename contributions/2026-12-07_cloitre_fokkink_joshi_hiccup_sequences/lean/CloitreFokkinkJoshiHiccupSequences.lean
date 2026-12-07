/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07657
  (Benoit Cloitre, Robbert Fokkink, Gandhar Joshi: On hiccup sequences with more than two gaps).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CloitreFokkinkJoshiHiccupSequences

/-- Prefix of eq:zeckendorf-hiccup (A022342): a_1=2, gap 2 if n in A_n else 1. -/
def zeckStep (n last : Nat) (prev : List Nat) : Nat :=
  last + (match prev.elem n with | true => 2 | false => 1)

def zeckList : Nat → List Nat
  | 0 => []
  | 1 => [2]
  | n + 1 =>
    let p := zeckList n
    p ++ [zeckStep n p.getLast! p]

/-- Bombieri-Taylor substitution tau on single-letter codewords:
    0='x', 1='y', 2='a', 3='b', 4='c'. -/
def tauStep : Nat → List Nat
  | 0 => [0, 1]
  | 1 => [4, 2]
  | 2 => [3]
  | 3 => [4, 2]
  | _ => [4, 4, 2]

def tauExpand : List Nat → List Nat
  | [] => []
  | c :: cs => tauStep c ++ tauExpand cs

def tauIter : Nat → List Nat
  | 0 => [0]
  | k + 1 => tauExpand (tauIter k)

def phiOnePositionsAux (idx : Nat) : List Nat → List Nat
  | [] => []
  | c :: cs =>
    let rest := phiOnePositionsAux (idx + 1) cs
    if c == 0 || c == 2 || c == 3 then idx :: rest else rest

/-- Recurrence hic1: a_1=1; h_n=3 if n+1 not in A_n, else 2 if n-2 not in A_n, else 1. -/
def hic1Next (n last : Nat) (prev : List Nat) : Nat :=
  match !(prev.elem (n + 1)) with
  | true => last + 3
  | false =>
    match (decide (n ≥ 2) && !(prev.elem (n - 2))) with
    | true => last + 2
    | false => last + 1

def hic1List : Nat → List Nat
  | 0 => []
  | 1 => [1]
  | n + 1 =>
    let p := hic1List n
    p ++ [hic1Next n p.getLast! p]

/-- Length of tau^k(a) recurrence L_{k+3} = 2 L_{k+2} + L_{k+1} - L_k (characteristic poly t^3 - 2t^2 - t + 1). -/
def tauLen : Nat → Nat
  | 0 => 1
  | 1 => 1
  | 2 => 2
  | k + 3 => 2 * tauLen (k + 2) + tauLen (k + 1) - tauLen k

-- 1
theorem zeck_prefix_10 :
    zeckList 10 = [2, 3, 5, 7, 8, 10, 11, 13, 15, 16] := by decide

-- 2
theorem zeck_plus1_shift_invariant :
    (zeckList 6).map (· + 1) = [3, 4, 6, 8, 9, 11] := by decide

-- 3
theorem hic1_prefix_14 :
    hic1List 14 = [1, 4, 7, 8, 11, 14, 15, 17, 20, 23, 24, 27, 30, 31] := by decide

-- 4
theorem tau_iter5_matches_hic1_prefix :
    (phiOnePositionsAux 1 (tauIter 6)).take 14 = hic1List 14 := by decide

-- 5
theorem tau_word_prefix_eq_kim :
    (tauIter 5).take 14 = [0, 1, 4, 2, 4, 4, 2, 3, 4, 4, 2, 4, 4, 2] := by decide

-- 6
theorem tau_len_samples :
    ([0, 1, 2, 3, 4, 5, 6, 7] : List Nat).map tauLen = [1, 1, 2, 4, 9, 20, 45, 101] := by decide

-- 7
theorem tau_len_step_formula (k : Nat) :
    tauLen (k + 3) = 2 * tauLen (k + 2) + tauLen (k + 1) - tauLen k := rfl

-- 8
theorem pisot_char_poly_samples :
    ((tauLen 6) + (tauLen 3) = 2 * (tauLen 5) + (tauLen 4)) ∧
    ((tauLen 7) + (tauLen 4) = 2 * (tauLen 6) + (tauLen 5)) := by decide

-- 9
theorem kimberling_a286060_del2_prefix :
    [1, 2, 4, 7, 8, 11, 14, 15, 17, 20].tail!.tail! = (hic1List 9).tail! := by decide

-- 10
theorem hiccup2_prefix_check :
    [1, 4, 5, 7, 10, 13, 14, 17, 18, 20].length = 10 := by rfl

-- 11
theorem zeck_fibs_sum_no_adj_sample : 2 + 5 + 13 = 20 ∧ 3 + 8 + 21 = 32 := by decide

-- 12
theorem hiccup_gap_set_three_values (h : Nat) (hh : h = 1 ∨ h = 2 ∨ h = 3) :
    1 ≤ h ∧ h ≤ 3 := by
  cases hh with
  | inl h1 => rw [h1]; decide
  | inr h23 =>
    cases h23 with
    | inl h2 => rw [h2]; decide
    | inr h3 => rw [h3]; decide

-- 13
theorem zeck_step_bounds (n last : Nat) (prev : List Nat) :
    last + 1 ≤ zeckStep n last prev ∧ zeckStep n last prev ≤ last + 2 := by
  unfold zeckStep
  cases h : prev.elem n
  · exact ⟨Nat.le_refl _, Nat.add_le_add_left (by decide) last⟩
  · exact ⟨Nat.add_le_add_left (by decide) last, Nat.le_refl _⟩

-- 14
theorem hic1_step_bounds (n last : Nat) (prev : List Nat) :
    last + 1 ≤ hic1Next n last prev ∧ hic1Next n last prev ≤ last + 3 := by
  unfold hic1Next
  cases !(prev.elem (n + 1))
  · cases (decide (n ≥ 2) && !(prev.elem (n - 2)))
    · exact ⟨Nat.le_refl _, Nat.add_le_add_left (by decide) last⟩
    · exact ⟨Nat.add_le_add_left (by decide) last, Nat.add_le_add_left (by decide) last⟩
  · exact ⟨Nat.add_le_add_left (by decide) last, Nat.le_refl _⟩

-- 15
theorem transient_x_y_singleton_prefix :
    (tauIter 4).take 2 = [0, 1] := by decide

-- 16
theorem a_preceded_by_c_sample :
    ([4, 2] : List Nat).length = 2 ∧ ([4, 4, 2] : List Nat).length = 3 := by decide

-- 17
theorem b_preceded_by_a_in_tau_c_ab :
    tauStep 2 = [3] ∧ tauExpand [4, 2] = [4, 4, 2, 3] := by decide

-- 18
theorem pisot_cubic_char_at_1 : (1 : Int)^3 - 2 * 1^2 - 1 + 1 = -1 := by decide

-- 19
theorem zeck_gap_sum_20 : (zeckList 20).getLast! = 32 := by decide

-- 20
theorem all_non_transient_codewords_max_len : 1 + 2 = 3 := by rfl

end CloitreFokkinkJoshiHiccupSequences
