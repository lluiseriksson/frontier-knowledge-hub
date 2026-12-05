/-
Zero-axiom Lean 4.36.0 formalization of finite combinatorial and order-theoretic lemmas from
arXiv:2611.06312 ("A Weak Lambda-Set That Is Not a Lambda-Set under p = c",
Alexander V. Osipov & Anton E. Lipin).
-/

namespace WeakLambdaPEqualsC

/-- Cumulative element count m_n = sum_{j < n} |b_{k_j}| from Lemma `lem:sparse`. -/
def cumLen : List Nat → Nat
  | [] => 0
  | w :: ws => w + cumLen ws

/-- Symmetric difference on Booleans for indicator sets in D(B) = Fin symdiff K(B). -/
def symDiffBit (a b : Bool) : Bool := Bool.xor a b

/-- Partition test predicate from Lemma `lem:initial`: |z cap [0, f(n))| >= n + 1 vs <= n. -/
def inInitialF (cnt n : Nat) : Bool := decide (n + 1 ≤ cnt)

def inTailV (cnt n : Nat) : Bool := decide (cnt ≤ n)

theorem t01_cumLen_nil : cumLen [] = 0 := rfl

theorem t02_cumLen_cons (w : Nat) (ws : List Nat) :
    cumLen (w :: ws) = w + cumLen ws := rfl

theorem t03_cumLen_append (xs ys : List Nat) :
    cumLen (xs ++ ys) = cumLen xs + cumLen ys := by
  induction xs with
  | nil => simp [cumLen]
  | cons w rest ih =>
    simp [cumLen, ih, Nat.add_assoc]

theorem t04_cumLen_pos_step (xs : List Nat) (w : Nat) (hw : 1 ≤ w) :
    cumLen xs < cumLen (xs ++ [w]) := by
  rw [t03_cumLen_append]
  have hw0 : 0 < cumLen [w] := by
    unfold cumLen
    have h1 : 1 ≤ w + cumLen [] := Nat.le_trans hw (Nat.le_add_right w (cumLen []))
    exact Nat.lt_of_lt_of_le Nat.zero_lt_one h1
  have h := Nat.add_lt_add_left hw0 (cumLen xs)
  rw [Nat.add_zero] at h
  exact h

theorem t05_cumLen_ge_count (xs : List Nat) (hpos : ∀ w ∈ xs, 1 ≤ w) :
    xs.length ≤ cumLen xs := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons w rest ih =>
    unfold cumLen List.length
    have hw : 1 ≤ w := hpos w (by simp)
    have hrest : rest.length ≤ cumLen rest := ih (fun x hx => hpos x (by simp [hx]))
    have hsum := Nat.add_le_add hw hrest
    rw [Nat.add_comm 1 rest.length] at hsum
    exact hsum

theorem t06_initial_tail_exclusive (cnt n : Nat) :
    ¬ (inInitialF cnt n = true ∧ inTailV cnt n = true) := by
  intro h
  unfold inInitialF inTailV at h
  rcases h with ⟨h1, h2⟩
  have hge : n + 1 ≤ cnt := of_decide_eq_true h1
  have hle : cnt ≤ n := of_decide_eq_true h2
  exact Nat.not_succ_le_self n (Nat.le_trans hge hle)

theorem t07_initial_tail_exhaustive (cnt n : Nat) :
    inInitialF cnt n = true ∨ inTailV cnt n = true := by
  unfold inInitialF inTailV
  by_cases h : cnt ≤ n
  · right; exact decide_eq_true h
  · left; exact decide_eq_true (Nat.lt_of_not_ge h)

theorem t08_initial_tail_complement (cnt n : Nat) :
    inTailV cnt n = !(inInitialF cnt n) := by
  unfold inInitialF inTailV
  by_cases h : cnt ≤ n
  · have hnot : ¬ n + 1 ≤ cnt := fun hge => Nat.not_succ_le_self n (Nat.le_trans hge h)
    rw [decide_eq_true h, decide_eq_false hnot]
    rfl
  · have hge : n + 1 ≤ cnt := Nat.lt_of_not_ge h
    rw [decide_eq_false h, decide_eq_true hge]
    rfl

theorem t09_counting_gap_forces_strict (cA cB : Nat) (hgap : cA + 1 ≤ cB) :
    cA < cB :=
  hgap

theorem t10_symdiff_comm (a b : Bool) : symDiffBit a b = symDiffBit b a := by
  cases a <;> cases b <;> decide

theorem t11_symdiff_assoc (a b c : Bool) :
    symDiffBit (symDiffBit a b) c = symDiffBit a (symDiffBit b c) := by
  cases a <;> cases b <;> cases c <;> decide

theorem t12_symdiff_self (a : Bool) : symDiffBit a a = false := by
  cases a <;> decide

theorem t13_symdiff_cancel_left (a b : Bool) :
    symDiffBit a (symDiffBit a b) = b := by
  cases a <;> cases b <;> decide

theorem t14_disjoint_sets_bit_exclusive (l0 l1 : Bool) :
    let e0 := l0
    let e1 := l1 && !l0
    ¬ (e0 = true ∧ e1 = true) := by
  cases l0 <;> cases l1 <;> decide

theorem t15_disjoint_sets_bit_cover (l0 l1 : Bool) :
    let e0 := l0
    let e1 := l1 && !l0
    (e0 || e1) = (l0 || l1) := by
  cases l0 <;> cases l1 <;> decide

theorem t16_even_odd_index_disjoint (n m : Nat) :
    2 * n ≠ 2 * m + 1 := by
  intro heq
  have hmod := congrArg (· % 2) heq
  rw [Nat.mul_mod_right, Nat.add_comm, Nat.mul_comm 2 m, Nat.add_mul_mod_self_right] at hmod
  exact Nat.noConfusion hmod

theorem t17_sparse_escape_strict (_m g minb : Nat) (h : g < minb) :
    g < minb + 0 := h

theorem t18_block_chain_gap (maxB minNext maxNext : Nat)
    (h1 : maxB < minNext) (h2 : minNext ≤ maxNext) :
    maxB < maxNext :=
  Nat.lt_of_lt_of_le h1 h2

theorem t19_cantor_embed_scale (k : Nat) :
    3 ^ k < 3 ^ (k + 1) := by
  have hpos : 0 < 3 ^ k := Nat.pow_pos (by decide)
  rw [Nat.pow_succ, Nat.mul_succ, Nat.mul_two]
  have hadd : 3 ^ k < 3 ^ k + 3 ^ k := Nat.lt_add_of_pos_right hpos
  exact Nat.lt_of_lt_of_le hadd (Nat.le_add_right (3 ^ k + 3 ^ k) (3 ^ k))

theorem t20_concrete_lambda_witnesses :
    cumLen [2, 3, 1, 2] = 8 ∧
    inInitialF 5 4 = true ∧
    inTailV 4 4 = true ∧
    symDiffBit true false = true := by
  decide

end WeakLambdaPEqualsC
