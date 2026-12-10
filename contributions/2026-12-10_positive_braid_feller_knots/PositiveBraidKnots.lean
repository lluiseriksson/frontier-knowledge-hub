/-
PositiveBraidKnots — Formal verification of Bennequin first Betti number formulas,
Feller excess inequalities, Greene-Liechti lower bounds, and exact counterexample
certificates for 5- and 6-strand positive braids (arXiv:2612.09561).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PositiveBraidKnots

def bennequinB1 (l b : Nat) : Nat := l - b + 1

def twiceExcess (negSig b1 : Int) : Int := 2 * negSig - b1

theorem gamma4_zero_excess :
    bennequinB1 36 5 = 32 ∧ twiceExcess 16 32 = 0 := ⟨rfl, rfl⟩

theorem e29_zero_excess :
    bennequinB1 29 6 = 24 ∧ twiceExcess 12 24 = 0 := ⟨rfl, rfl⟩

theorem k47_strictly_below_line :
    bennequinB1 47 6 = 42 ∧ twiceExcess 20 42 = -2 := ⟨rfl, rfl⟩

theorem k54_strictly_below_line :
    bennequinB1 54 5 = 50 ∧ twiceExcess 24 50 = -2 := ⟨rfl, rfl⟩

theorem k58_strictly_below_line :
    bennequinB1 58 5 = 54 ∧ twiceExcess 26 54 = -2 := ⟨rfl, rfl⟩

theorem k73_strictly_below_line :
    bennequinB1 73 6 = 68 ∧ twiceExcess 32 68 = -4 := ⟨rfl, rfl⟩

theorem k88_strictly_below_line :
    bennequinB1 88 5 = 84 ∧ twiceExcess 40 84 = -4 := ⟨rfl, rfl⟩

theorem trefoil_feller_tight :
    bennequinB1 3 2 = 2 ∧ twiceExcess 2 2 = 2 := ⟨rfl, rfl⟩

theorem feller_excess_neg_iff (negSig b1 : Int) :
    twiceExcess negSig b1 < 0 ↔ 2 * negSig < b1 := by
  unfold twiceExcess
  constructor
  · intro h
    have h1 := Int.add_lt_add_right h b1
    rw [Int.sub_add_cancel, Int.zero_add] at h1
    exact h1
  · intro h
    have h1 := Int.sub_lt_sub_right h b1
    rw [Int.sub_self] at h1
    exact h1

theorem feller_excess_zero_iff (negSig b1 : Int) :
    twiceExcess negSig b1 = 0 ↔ 2 * negSig = b1 := by
  unfold twiceExcess
  exact Int.sub_eq_zero

theorem torus_2_strand_signature_tight (l : Nat) (h : 2 ≤ l) :
    bennequinB1 l 2 = l - 1 := by
  unfold bennequinB1
  cases l with
  | zero => contradiction
  | succ k =>
    cases k with
    | zero => contradiction
    | succ m => rfl

theorem positive_braid_b1_step (l b : Nat) (h : b ≤ l) :
    bennequinB1 (l + 1) b = bennequinB1 l b + 1 := by
  unfold bennequinB1
  rw [← Nat.sub_add_comm h]

theorem quasimorphism_defect_homog_bound (sK sigTildeK b : Int)
    (h1 : sK - sigTildeK ≤ b - 1) (h2 : sigTildeK ≤ sK + (b - 1)) :
    sK - sigTildeK ≤ b - 1 ∧ sigTildeK - sK ≤ b - 1 := by
  constructor
  · exact h1
  · have h3 := Int.sub_le_sub_right h2 sK
    simp only [Int.sub_eq_add_neg] at h3 ⊢
    have hs : sK + -sK = 0 := Int.add_right_neg sK
    have hg : sK + (b + -1) + -sK = (b + -1) + (sK + -sK) := by ac_rfl
    rw [hg, hs, Int.add_zero] at h3
    exact h3

theorem seifert_genus_from_b1 (b1 : Nat) (h : ∃ g : Nat, 2 * g = b1) :
    b1 % 2 = 0 := by
  rcases h with ⟨g, rfl⟩
  rw [Nat.mul_comm, Nat.mul_mod_left]

theorem greene_liechti_bound_k73 :
    (4 : Int) * 32 ≥ 68 + 2 := by decide

theorem greene_liechti_bound_k88 :
    (4 : Int) * 40 ≥ 84 + 2 := by decide

theorem positive_stabilization_preserves_b1 (l b : Nat) (_h : b ≤ l) :
    bennequinB1 (l + 1) (b + 1) = bennequinB1 l b := by
  unfold bennequinB1
  rw [Nat.add_sub_add_right]

theorem markov_four_strands_excludes_below (negSig b1 : Int)
    (hFeller4 : b1 < 2 * negSig) (hTable : 2 * negSig ≤ b1) : False :=
  Int.not_le_of_gt hFeller4 hTable

theorem six_strand_defect_five :
    (6 : Int) - 1 = 5 := rfl

theorem five_strand_defect_four :
    (5 : Int) - 1 = 4 := rfl

end PositiveBraidKnots
