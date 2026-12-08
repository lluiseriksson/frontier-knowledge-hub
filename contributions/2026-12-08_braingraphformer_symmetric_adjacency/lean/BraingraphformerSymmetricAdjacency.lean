/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11648
  Aghdam et al. — BrainGraphFormer: Anatomy-Aware Image-to-Graph Connectivity
  (20 theorems, Init-only).
-/

namespace BraingraphformerSymmetricAdjacency

def edgeCount (n : Nat) : Nat := (n * (n - 1)) / 2

def stdEdgeNum (g gbar : Int) : Int := g - gbar

def symEntry (i j a : Int) : Int := if i = j then 0 else a

theorem edgeCount_zero : edgeCount 0 = 0 := rfl

theorem edgeCount_one : edgeCount 1 = 0 := rfl

theorem edgeCount_two : edgeCount 2 = 1 := rfl

theorem edgeCount_six : edgeCount 6 = 15 := rfl

theorem edgeCount_ten : edgeCount 10 = 45 := rfl

theorem edgeCount_step (n : Nat) :
    (n + 1) * n = n * (n - 1) + 2 * n := by
  cases n with
  | zero => rfl
  | succ m =>
    rw [Nat.succ_sub_one, Nat.mul_comm (m + 1 + 1) (m + 1)]
    have h1 : (m + 1) * (m + 1) = (m + 1) * m + (m + 1) := Nat.mul_succ (m + 1) m
    have h2 : 2 * (m + 1) = (m + 1) + (m + 1) := Nat.two_mul (m + 1)
    rw [h2, <- Nat.add_assoc ((m + 1) * m) (m + 1) (m + 1)]
    rw [<- h1, <- Nat.mul_succ (m + 1) (m + 1)]

theorem stdEdgeNum_at_mean (m : Int) : stdEdgeNum m m = 0 :=
  Int.sub_self m

theorem stdEdgeNum_antisymm (a b : Int) :
    stdEdgeNum a b = -(stdEdgeNum b a) :=
  (Int.neg_sub b a).symm

theorem stdEdgeNum_shift (g gbar s : Int) :
    stdEdgeNum (g + s) (gbar + s) = stdEdgeNum g gbar :=
  Int.add_sub_add_right g s gbar

theorem stdEdgeNum_mono {g1 g2 gbar : Int} (h : g1 <= g2) :
    stdEdgeNum g1 gbar <= stdEdgeNum g2 gbar :=
  Int.sub_le_sub_right h gbar

theorem stdEdgeNum_anti_mean {g m1 m2 : Int} (h : m1 <= m2) :
    stdEdgeNum g m2 <= stdEdgeNum g m1 :=
  Int.sub_le_sub_left h g

theorem stdEdgeNum_zero_pair_sum (x y : Int) :
    stdEdgeNum x y + stdEdgeNum y x = 0 := by
  unfold stdEdgeNum
  rw [@Int.sub_eq_add_neg x y, @Int.sub_eq_add_neg y x]
  rw [Int.add_assoc x (-y) (y + -x), <- Int.add_assoc (-y) y (-x)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem symEntry_diag (i a : Int) : symEntry i i a = 0 := by
  unfold symEntry
  split
  · rfl
  · next h => exact absurd rfl h

theorem symEntry_off_diag {i j : Int} (h : ¬(i = j)) (a : Int) :
    symEntry i j a = a := by
  unfold symEntry
  split
  · next heq => exact absurd heq h
  · rfl

theorem symEntry_symm_val (i j a : Int) : symEntry i j a = symEntry j i a := by
  unfold symEntry
  split
  · next hij =>
    subst hij
    split
    · rfl
    · next hn => exact absurd rfl hn
  · next hnij =>
    split
    · next hji => exact absurd hji.symm hnij
    · rfl

theorem symEntry_zero_a (i j : Int) : symEntry i j 0 = 0 := by
  unfold symEntry
  split <;> rfl

theorem bg_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem symEntry_sq_nonneg (i j a : Int) :
    0 <= symEntry i j a * symEntry i j a :=
  bg_sq_nonneg _

theorem stdEdgeNum_sample : stdEdgeNum 15 10 = 5 := rfl

theorem edgeCount_sample : edgeCount 12 = 66 := rfl

end BraingraphformerSymmetricAdjacency
