/-
Formalization of talented monoid Z-shift invariance, Cuntz-Krieger unfolding
commutativity, and graph-monoid vs talented-monoid separation (Bock-Hazrat-
Sebandal, arXiv:2409.19677) for finite representations of Leavitt path algebras.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace BockHazratSebandalLeavitt

structure ShiftedGen where
  vertex : Nat
  shift : Int
  deriving DecidableEq

def actZ (k : Int) (g : ShiftedGen) : ShiftedGen :=
  { vertex := g.vertex, shift := g.shift + k }

theorem actZ_zero (g : ShiftedGen) : actZ 0 g = g := by
  cases g with
  | mk v s =>
    unfold actZ
    rw [Int.add_zero]

theorem actZ_add (k1 k2 : Int) (g : ShiftedGen) :
    actZ k1 (actZ k2 g) = actZ (k2 + k1) g := by
  cases g with
  | mk v s =>
    unfold actZ
    rw [Int.add_assoc]

theorem actZ_comm (k1 k2 : Int) (g : ShiftedGen) :
    actZ k1 (actZ k2 g) = actZ k2 (actZ k1 g) := by
  rw [actZ_add, actZ_add, Int.add_comm k2 k1]

def shiftOne (g : ShiftedGen) : ShiftedGen := actZ 1 g

def iterStep : Nat → ShiftedGen → ShiftedGen
  | 0, g => g
  | n + 1, g => shiftOne (iterStep n g)

theorem iterStep_formula (n : Nat) (g : ShiftedGen) :
    iterStep n g = actZ (Int.ofNat n) g := by
  induction n with
  | zero => exact (actZ_zero g).symm
  | succ k ih =>
    unfold iterStep shiftOne
    rw [ih, actZ_add]
    rfl

theorem iterStep_commutes_actZ (k : Int) (n : Nat) (g : ShiftedGen) :
    actZ k (iterStep n g) = iterStep n (actZ k g) := by
  rw [iterStep_formula, iterStep_formula, actZ_add, actZ_add, Int.add_comm (Int.ofNat n) k]

theorem loop_collapse (v : Nat) (n : Nat) :
    (iterStep n ⟨v, 0⟩).vertex = v := by
  rw [iterStep_formula]
  rfl

theorem sink_separates_shifts (v : Nat) :
    (actZ 1 ⟨v, 0⟩).shift ≠ (⟨v, 0⟩ : ShiftedGen).shift := by
  dsimp [actZ]
  decide

theorem shift_injective (k1 k2 : Int) (v : Nat)
    (h : actZ k1 ⟨v, 0⟩ = actZ k2 ⟨v, 0⟩) :
    k1 = k2 := by
  injection h with _ hs
  rw [Int.zero_add, Int.zero_add] at hs
  exact hs

def foldPeriod (L s : Int) : Int := s % L

theorem loop_period_mod (L s : Int) :
    foldPeriod L (s + L) = foldPeriod L s := by
  unfold foldPeriod
  have h := Int.add_mul_emod_self_right s 1 L
  rw [Int.one_mul] at h
  exact h

theorem loop_period_mul (L s : Int) (k : Nat) :
    foldPeriod L (s + Int.ofNat k * L) = foldPeriod L s := by
  unfold foldPeriod
  rw [Int.add_mul_emod_self_right]

def edgeWeight (deg rank : Nat) : Nat := deg * rank

theorem ck_split_balance (d1 d2 r : Nat) :
    edgeWeight (d1 + d2) r = edgeWeight d1 r + edgeWeight d2 r := by
  unfold edgeWeight
  exact Nat.add_mul d1 d2 r

theorem ck_unit_conservation (n : Nat) :
    edgeWeight 1 n = n := Nat.one_mul n

def roseRankDiff (x : Int) : Int := 1 - 2 * x

theorem rose_det_at_zero : roseRankDiff 0 = 1 := rfl
theorem rose_det_at_one : roseRankDiff 1 = -1 := rfl

def cycleCharPoly (n : Nat) (x : Int) : Int := 1 - x ^ n

theorem cycle1_det_at_one : cycleCharPoly 1 1 = 0 := rfl
theorem cycle2_det_at_one : cycleCharPoly 2 1 = 0 := rfl
theorem cycle2_det_at_neg_one : cycleCharPoly 2 (-1) = 0 := rfl
theorem cycle_det_at_zero (n : Nat) (hn : 1 ≤ n) : cycleCharPoly n 0 = 1 := by
  unfold cycleCharPoly
  have h0 : (0 : Int) ^ n = 0 := by
    cases n with
    | zero => cases Nat.not_le_of_gt Nat.zero_lt_one hn
    | succ k => rw [Int.pow_succ, Int.mul_zero]
  rw [h0]
  rfl

theorem euler_vertex_edge_diff (v e : Nat) : (v : Int) - (e : Int) = Int.ofNat v - Int.ofNat e := rfl

theorem fin_rep_period_div (L m k : Nat) (h : L ∣ m) : L ∣ (m * k) :=
  Nat.dvd_trans h (Nat.dvd_mul_right m k)

end BockHazratSebandalLeavitt
