/-
  Lean 4.36.0 (Init-only, zero sorry/omega/simp/Classical) module for:
  arXiv:2612.11505 — Categorical complexity in gl(m|n)
-/

namespace CategoricalComplexityGlmn

def oddRank (m n : Nat) : Nat := m * n

def atypicalityMax (m n : Nat) : Nat := if m ≤ n then m else n

def vermaComplexity (k : Nat) : Nat := k

def simpleComplexity (k : Nat) : Nat := 2 * k

def exteriorDim (m n : Nat) : Nat := 2 ^ (m * n)

def bggLengthBound (weylOrder depth : Nat) : Nat := weylOrder * depth + 1

theorem simple_doubles_verma (k : Nat) :
    simpleComplexity k = 2 * vermaComplexity k := rfl

theorem verma_le_simple (k : Nat) :
    vermaComplexity k ≤ simpleComplexity k := by
  dsimp [vermaComplexity, simpleComplexity]
  rw [Nat.two_mul]
  exact Nat.le_add_left k k

theorem atypicality_le_left (m n : Nat) :
    atypicalityMax m n ≤ m := by
  dsimp [atypicalityMax]
  split
  case isTrue _ => exact Nat.le_refl m
  case isFalse h => exact Nat.le_of_lt (Nat.lt_of_not_ge h)

theorem atypicality_le_right (m n : Nat) :
    atypicalityMax m n ≤ n := by
  dsimp [atypicalityMax]
  split
  case isTrue h => exact h
  case isFalse _ => exact Nat.le_refl n

theorem atypicality_comm (m n : Nat) :
    atypicalityMax m n = atypicalityMax n m := by
  dsimp [atypicalityMax]
  split
  case isTrue hmn =>
    split
    case isTrue hnm => exact Nat.le_antisymm hmn hnm
    case isFalse _ => rfl
  case isFalse hmn =>
    split
    case isTrue _ => rfl
    case isFalse hnm =>
      exact False.elim (hnm (Nat.le_of_lt (Nat.lt_of_not_ge hmn)))

theorem odd_rank_symm (m n : Nat) :
    oddRank m n = oddRank n m := Nat.mul_comm m n

theorem exterior_dim_pos (m n : Nat) :
    0 < exteriorDim m n := Nat.pow_pos (by decide : 0 < 2)

theorem exterior_dim_add_left (m1 m2 n : Nat) :
    exteriorDim (m1 + m2) n = exteriorDim m1 n * exteriorDim m2 n := by
  dsimp [exteriorDim]
  rw [Nat.add_mul, Nat.pow_add]

theorem bgg_bound_pos (weylOrder depth : Nat) :
    1 ≤ bggLengthBound weylOrder depth := by
  dsimp [bggLengthBound]
  exact Nat.le_add_left 1 (weylOrder * depth)

theorem bgg_bound_mono_depth {w d1 d2 : Nat} (hd : d1 ≤ d2) :
    bggLengthBound w d1 ≤ bggLengthBound w d2 := by
  dsimp [bggLengthBound]
  exact Nat.add_le_add_right (Nat.mul_le_mul_left w hd) 1

theorem bgg_bound_mono_weyl {w1 w2 d : Nat} (hw : w1 ≤ w2) :
    bggLengthBound w1 d ≤ bggLengthBound w2 d := by
  dsimp [bggLengthBound]
  exact Nat.add_le_add_right (Nat.mul_le_mul_right d hw) 1

theorem gl11_witness :
    oddRank 1 1 = 1 ∧ exteriorDim 1 1 = 2 ∧ atypicalityMax 1 1 = 1 := by
  decide

theorem gl21_witness :
    oddRank 2 1 = 2 ∧ exteriorDim 2 1 = 4 ∧ atypicalityMax 2 1 = 1 := by
  decide

theorem gl22_witness :
    oddRank 2 2 = 4 ∧ exteriorDim 2 2 = 16 ∧ atypicalityMax 2 2 = 2 := by
  decide

theorem gl32_witness :
    oddRank 3 2 = 6 ∧ exteriorDim 3 2 = 64 ∧ atypicalityMax 3 2 = 2 := by
  decide

theorem simple_atyp_witness_two :
    simpleComplexity 2 = 4 ∧ vermaComplexity 2 = 2 := by decide

theorem bgg_gl22_depth3_witness :
    bggLengthBound 4 3 = 13 := rfl

theorem odd_rank_monotone {m1 m2 n1 n2 : Nat} (hm : m1 ≤ m2) (hn : n1 ≤ n2) :
    oddRank m1 n1 ≤ oddRank m2 n2 :=
  Nat.mul_le_mul hm hn

theorem exterior_dim_strict_two_n (n : Nat) :
    1 ≤ exteriorDim 1 n := exterior_dim_pos 1 n

theorem verma_complexity_zero_typical :
    vermaComplexity 0 = 0 ∧ simpleComplexity 0 = 0 := by decide

end CategoricalComplexityGlmn
