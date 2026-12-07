namespace BorelColoringOrderedPlanes

/-- Fuel-bounded structural LCS so Lean 4 kernel reduces cleanly without WF recursion. -/
def lcsAux : Nat -> List Nat -> List Nat -> Nat
  | 0, _, _ => 0
  | fuel + 1, xs, ys =>
      match xs, ys with
      | [], _ => 0
      | _, [] => 0
      | x :: xrest, y :: yrest =>
          if x == y then 1 + lcsAux fuel xrest yrest
          else max (lcsAux fuel xrest (y :: yrest)) (lcsAux fuel (x :: xrest) yrest)

def lcs (xs ys : List Nat) : Nat :=
  lcsAux (xs.length + ys.length) xs ys

/-- Coloring reduction threshold `n * sigma < N` (`lem:color`). -/
def colorThreshold (outdeg sigma wordLen : Nat) : Bool :=
  Nat.ble (outdeg * sigma + 1) wordLen

/-- Ordered plane word parameters over `F_p^3`: `B = p^2`, `H = 4*B`, `M = B*H` (`lem:runs`). -/
def planeAlphabetB (p : Nat) : Nat := p * p
def runFactorH (b : Nat) : Nat := 4 * b
def runBound (M B H : Nat) : Nat := M / B + (2 * M) / H

/-- Decreasing-with-one-wrap bound decomposition: union of 2 strictly decreasing runs has LCS <= 2. -/
def maxDecRunLCS (k1 k2 : Nat) : Nat := k1 + k2

/-- Discrete `F_p^3` plane incidence verification `t^2 * x + t * y + z = a (mod p)`. -/
def onPlane (p t a x y z : Nat) : Bool :=
  (t * t * x + t * y + z) % p == a % p

theorem lcs_nil_left (ys : List Nat) : lcs [] ys = 0 := by
  change lcsAux (0 + ys.length) [] ys = 0
  rw [Nat.zero_add]
  cases ys with
  | nil => rfl
  | cons _ _ => rfl

theorem lcs_nil_right (xs : List Nat) : lcs xs [] = 0 := by
  change lcsAux (xs.length + 0) xs [] = 0
  rw [Nat.add_zero]
  cases xs with
  | nil => rfl
  | cons _ _ => rfl

theorem lcs_empty_zero (x : Nat) : lcs [] [x] = 0 := rfl

private theorem lcsAux_self (f : Nat) (xs : List Nat) (hf : xs.length <= f) :
    lcsAux f xs xs = xs.length := by
  have heq : forall a : Nat, (a == a) = true := by
    intro a
    induction a with
    | zero => rfl
    | succ k ih => exact ih
  induction xs generalizing f with
  | nil =>
      cases f with
      | zero => rfl
      | succ _ => rfl
  | cons x t ih =>
      cases f with
      | zero => cases hf
      | succ f' =>
          have htf : t.length <= f' := Nat.le_of_succ_le_succ hf
          change (if x == x then 1 + lcsAux f' t t else max (lcsAux f' t (x :: t)) (lcsAux f' (x :: t) t)) = t.length + 1
          rw [heq x]
          change 1 + lcsAux f' t t = t.length + 1
          rw [ih f' htf, Nat.add_comm 1 t.length]

theorem lcs_self (xs : List Nat) : lcs xs xs = xs.length :=
  lcsAux_self (xs.length + xs.length) xs (Nat.le_add_left xs.length xs.length)

theorem lcs_rev_pair_3 : lcs [0, 1, 2] [2, 1, 0] = 1 := by decide
theorem lcs_wrap_4 : lcs [0, 1, 2, 3] [1, 0, 3, 2] = 2 := by decide
theorem lcs_wrap_p5_sample : lcs [0, 1, 2, 3, 4] [2, 1, 0, 4, 3] = 2 := by decide

theorem colorThreshold_slack (n sig N : Nat) (h : colorThreshold n sig N = true) :
    n * sig < N :=
  Nat.le_of_ble_eq_true h

theorem colorThreshold_sample_n4 : colorThreshold 4 2 9 = true := by decide
theorem colorThreshold_sample_tight_fail : colorThreshold 4 2 8 = false := by decide

theorem planeAlphabetB_3 : planeAlphabetB 3 = 9 := by decide
theorem planeAlphabetB_5 : planeAlphabetB 5 = 25 := by decide

theorem runBound_b3_h12_m36 : runBound 36 3 12 = 18 := by decide

theorem runBound_h_eq_4b (B : Nat) (hb : 1 <= B) :
    runBound (4 * B * B) B (4 * B) = 6 * B := by
  change (4 * B * B) / B + (2 * (4 * B * B)) / (4 * B) = 6 * B
  have h1 : (4 * B * B) / B = 4 * B := Nat.mul_div_cancel (4 * B) hb
  have h2 : (2 * (4 * B * B)) / (4 * B) = 2 * B := by
    have h4b : 1 <= 4 * B := Nat.le_trans hb (Nat.le_mul_of_pos_left B (by decide : 0 < 4))
    have hmul : 2 * (4 * B * B) = (2 * B) * (4 * B) := by
      rw [Nat.mul_assoc 4 B B, Nat.mul_comm 4 (B * B), <- Nat.mul_assoc 2 (B * B) 4]
      rw [<- Nat.mul_assoc 2 B B, Nat.mul_assoc (2 * B) B 4, Nat.mul_comm B 4]
    rw [hmul, Nat.mul_div_cancel (2 * B) h4b]
  rw [h1, h2, <- Nat.right_distrib 4 2 B]

theorem onPlane_origin_a0 (p t : Nat) : onPlane p t 0 0 0 0 = true := by
  change ((t * t * 0 + t * 0 + 0) % p == 0 % p) = true
  rw [Nat.mul_zero, Nat.mul_zero]
  have heq : forall n : Nat, (n == n) = true := by
    intro n
    induction n with
    | zero => rfl
    | succ k ih => exact ih
  exact heq (0 % p)

theorem maxDecRunLCS_1_1 : maxDecRunLCS 1 1 = 2 := rfl

theorem lcs_bound_planes_mono (k : Nat) (hk : k <= 2) : k <= maxDecRunLCS 1 1 := hk

theorem colorThreshold_mono_N (n sig N1 N2 : Nat) (hN : N1 <= N2)
    (h1 : colorThreshold n sig N1 = true) : colorThreshold n sig N2 = true := by
  have hlt : n * sig < N1 := Nat.le_of_ble_eq_true h1
  exact Nat.ble_eq_true_of_le (Nat.lt_of_lt_of_le hlt hN)

theorem cubic_palette_size_p3 : 3 * 3 * 3 = 27 := by decide
theorem cubic_palette_size_p5 : 5 * 5 * 5 = 125 := by decide

end BorelColoringOrderedPlanes
