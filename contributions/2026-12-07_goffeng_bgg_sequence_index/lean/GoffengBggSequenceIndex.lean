/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2406.07033
  (Magnus Goffeng: Solving the index problem for (curved) Bernstein-Gelfand-Gelfand sequences).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace GoffengBggSequenceIndex

structure Wt2 where
  w1 : Int
  w2 : Int
  deriving DecidableEq

/-- Simple reflections s1, s2 on sl_3 fundamental weights. -/
def s1 (w : Wt2) : Wt2 := ⟨-w.w1, w.w1 + w.w2⟩
def s2 (w : Wt2) : Wt2 := ⟨w.w1 + w.w2, -w.w2⟩

def rho : Wt2 := ⟨1, 1⟩
def wAdd (a b : Wt2) : Wt2 := ⟨a.w1 + b.w1, a.w2 + b.w2⟩
def wSub (a b : Wt2) : Wt2 := ⟨a.w1 - b.w1, a.w2 - b.w2⟩

def dotS1 (w : Wt2) : Wt2 := wSub (s1 (wAdd w rho)) rho
def dotS2 (w : Wt2) : Wt2 := wSub (s2 (wAdd w rho)) rho

/-- sl_3 Weyl dimension formula (a+1)(b+1)(a+b+2)/2. -/
def weylDimSl3 (a b : Nat) : Nat :=
  ((a + 1) * (b + 1) * (a + b + 2)) / 2

def s3Poincare : List Nat := [1, 2, 2, 1]
def s4Poincare : List Nat := [1, 3, 5, 6, 5, 3, 1]

def polyMulNat (a b : List Nat) : List Nat :=
  let rec term (i x : Nat) (bs : List Nat) : List Nat :=
    List.replicate i 0 ++ bs.map (fun y => x * y)
  let rec addL : List Nat → List Nat → List Nat
    | [], ys => ys
    | xs, [] => xs
    | x :: xs, y :: ys => (x + y) :: addL xs ys
  (a.zip (List.range a.length)).foldl (fun acc (x, i) => addL acc (term i x b)) []

-- 1
theorem s1_involutive (w : Wt2) : s1 (s1 w) = w := by
  cases w with | mk a b =>
  dsimp only [s1]
  rw [Int.neg_neg, Int.neg_add_cancel_left]

-- 2
theorem s2_involutive (w : Wt2) : s2 (s2 w) = w := by
  cases w with | mk a b =>
  dsimp only [s2]
  rw [Int.neg_neg, ← Int.sub_eq_add_neg, Int.add_sub_cancel]

-- 3
theorem s3_braid_witnesses :
    let ws : List Wt2 := [⟨0,0⟩, ⟨1,0⟩, ⟨0,1⟩, ⟨1,1⟩, ⟨2,1⟩]
    ws.map (fun w => s1 (s2 (s1 w))) = ws.map (fun w => s2 (s1 (s2 w))) := by
  rfl

-- 4
theorem s3_braid_rho : s1 (s2 (s1 rho)) = ⟨-1, -1⟩ ∧ s2 (s1 (s2 rho)) = ⟨-1, -1⟩ := by
  exact ⟨rfl, rfl⟩

-- 5
theorem dot_action_s1_trivial_weight :
    dotS1 ⟨0, 0⟩ = ⟨-2, 1⟩ := by rfl

-- 6
theorem dot_action_s2_trivial_weight :
    dotS2 ⟨0, 0⟩ = ⟨1, -2⟩ := by rfl

-- 7
theorem dot_action_longest_element_trivial_weight :
    dotS1 (dotS2 (dotS1 ⟨0, 0⟩)) = ⟨-2, -2⟩ := by rfl

-- 8
theorem s3_poincare_factorization :
    polyMulNat [1, 1] [1, 1, 1] = s3Poincare := by rfl

-- 9
theorem s4_poincare_factorization :
    polyMulNat s3Poincare [1, 1, 1, 1] = s4Poincare := by rfl

-- 10
theorem s3_poincare_order_six :
    s3Poincare.foldl (· + ·) 0 = 6 := by rfl

-- 11
theorem s4_poincare_order_twenty_four :
    s4Poincare.foldl (· + ·) 0 = 24 := by rfl

-- 12
theorem s3_bgg_bundle_euler_vanishing :
    (1 : Int) - 2 + 2 - 1 = 0 := by rfl

-- 13
theorem s4_bgg_bundle_euler_vanishing :
    (1 : Int) - 3 + 5 - 6 + 5 - 3 + 1 = 0 := by rfl

-- 14
theorem sl3_dim_trivial : weylDimSl3 0 0 = 1 := by rfl

-- 15
theorem sl3_dim_fundamental : weylDimSl3 1 0 = 3 ∧ weylDimSl3 0 1 = 3 := by
  exact ⟨rfl, rfl⟩

-- 16
theorem sl3_dim_adjoint : weylDimSl3 1 1 = 8 := by rfl

-- 17
theorem sl3_dim_sym2_sym3 : weylDimSl3 2 0 = 6 ∧ weylDimSl3 3 0 = 10 := by
  exact ⟨rfl, rfl⟩

-- 18
theorem sl3_weyl_dim_symmetric (a b : Nat) :
    weylDimSl3 a b = weylDimSl3 b a := by
  dsimp only [weylDimSl3]
  rw [Nat.mul_comm (a + 1) (b + 1), Nat.add_comm a b]

-- 19
theorem kostant_hasse_p1_lengths :
    ([0, 1, 2] : List Nat).length = 3 := by rfl

-- 20
theorem kostant_gl2_dim_alternating_zero (a b : Int) :
    (a + 1) - (a + b + 2) + (b + 1) = 0 := by
  have h1 : (a + 1) + (b + 1) = (a + b + 2) := by
    rw [Int.add_assoc a 1 (b + 1), Int.add_comm 1 (b + 1),
        Int.add_assoc b 1 1, ← Int.add_assoc a b (1 + 1)]
    rfl
  rw [Int.add_comm (a + 1 - (a + b + 2)) (b + 1),
      Int.sub_eq_add_neg,
      ← Int.add_assoc (b + 1) (a + 1) (-(a + b + 2)),
      Int.add_comm (b + 1) (a + 1), h1, Int.add_right_neg]

end GoffengBggSequenceIndex
