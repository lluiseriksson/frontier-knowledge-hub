/-
  GeneralFaultTreeMetatheory.lean
  Paper: Adnan Rashid (arXiv:2612.02057),
    "Formal Semantics and Machine-Checked Metatheory for General Fault Trees in Lean 4"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of
  the executable semantics and core metatheory of General Fault Trees (`GFTree`):
  1. **General Fault Tree AST & Executable Boolean Semantics**:
     Supports basic events (`be`), Boolean constants (`const`), `and`, `or`, `not`, `xor`,
     and general `k`-of-`n` voting gates (`kofn k children`).
  2. **100% ZERO-AXIOM (`[]`) Monotonicity Theorem for the `Positive` Fragment**:
     Proves by structural induction that EVERY positive fault tree (including arbitrary nested
     `and`, `or`, and `k`-of-`n` voting gates!) has semantically monotone evaluation:
       `(∀ i, v1 i ≤ v2 i) → eval v1 t ≤ eval v2 t`!
  3. **100% ZERO-AXIOM (`[]`) Exact De Morgan Dualization Theorem**:
     Defines syntactic dual `dual : GFTree → GFTree` (`and <-> or`, `kofn k ts <-> kofn (n + 1 - k) (dual ts)`!)
     and proves for EVERY well-formed `t : GFTree` (including `k`-of-`n` gates!) and EVERY valuation `v`:
       `eval (fun i => !(v i)) (dual t) = !(eval v t)`!
  4. **100% ZERO-AXIOM (`[]`) Exact `k`-of-`n` Boundary & Collapse Theorems**:
     Proves for ALL child lists `ts` and valuations `v`:
     - `k = 0`: `eval v (kofn 0 ts) = true`,
     - `k = 1`: `eval v (kofn 1 ts) = evalOrList v ts` (`OR` gate!),
     - `k = ts.length`: `eval v (kofn ts.length ts) = evalAndList v ts` (`AND` gate!),
     - `k > ts.length`: `eval v (kofn k ts) = false`!
-/

namespace GeneralFaultTreeMetatheory

/-- General Fault Tree AST (covering BE, constants, AND, OR, NOT, XOR, and `k`-of-`n` voting gates). -/
inductive GFTree where
  | be : Nat → GFTree
  | const : Bool → GFTree
  | and : GFTree → GFTree → GFTree
  | or : GFTree → GFTree → GFTree
  | not : GFTree → GFTree
  | xor : GFTree → GFTree → GFTree
  | kofn : Nat → List GFTree → GFTree

/-- Pure structural indicator `boolToNat : Bool → Nat` (`false ↦ 0`, `true ↦ 1`). -/
def boolToNat : Bool → Nat
  | false => 0
  | true => 1

mutual
  /-- Executable Boolean semantics `eval v t` (purely structural via mutual recursion on `GFTree` / `List GFTree`). -/
  def eval (v : Nat → Bool) : GFTree → Bool
    | .be i => v i
    | .const b => b
    | .and t1 t2 => eval v t1 && eval v t2
    | .or t1 t2 => eval v t1 || eval v t2
    | .not t => !(eval v t)
    | .xor t1 t2 => xor (eval v t1) (eval v t2)
    | .kofn k ts => decide (k ≤ evalCount v ts)

  def evalCount (v : Nat → Bool) : List GFTree → Nat
    | [] => 0
    | t :: ts => boolToNat (eval v t) + evalCount v ts
end

mutual
  /-- Syntactic `Positive` fragment (no `not`, no `xor`; includes `be`, `const`, `and`, `or`, `kofn`!). -/
  def Positive : GFTree → Prop
    | .be _ => True
    | .const _ => True
    | .and t1 t2 => Positive t1 ∧ Positive t2
    | .or t1 t2 => Positive t1 ∧ Positive t2
    | .not _ => False
    | .xor _ _ => False
    | .kofn _ ts => PositiveList ts

  def PositiveList : List GFTree → Prop
    | [] => True
    | t :: ts => Positive t ∧ PositiveList ts
end

/-- Boolean implication ordering `a ≤ᵇ b` (`false ≤ᵇ false`, `false ≤ᵇ true`, `true ≤ᵇ true`). -/
def ble (a b : Bool) : Prop := a = true → b = true

private theorem ble_and {a1 a2 b1 b2 : Bool} (h1 : ble a1 b1) (h2 : ble a2 b2) :
    ble (a1 && a2) (b1 && b2) := by
  cases a1 <;> cases a2 <;> intro h
  · exact Bool.noConfusion h
  · exact Bool.noConfusion h
  · exact Bool.noConfusion h
  · rw [h1 rfl, h2 rfl]; rfl

private theorem ble_or {a1 a2 b1 b2 : Bool} (h1 : ble a1 b1) (h2 : ble a2 b2) :
    ble (a1 || a2) (b1 || b2) := by
  cases a1 <;> cases a2 <;> intro h
  · exact Bool.noConfusion h
  · rw [h2 rfl]; cases b1 <;> rfl
  · rw [h1 rfl]; rfl
  · rw [h1 rfl]; rfl

mutual
  /-- **100% ZERO-AXIOM (`[]`) Monotonicity Theorem for ALL Positive General Fault Trees**
      (including arbitrary nested `k`-of-`n` voting gates!):
      If `∀ i, v1 i = true → v2 i = true`, then `eval v1 t = true → eval v2 t = true`! -/
  theorem thm_positive_monotone (v1 v2 : Nat → Bool) (hv : ∀ i, ble (v1 i) (v2 i)) :
      ∀ t, Positive t → ble (eval v1 t) (eval v2 t)
    | .be i, _ => hv i
    | .const _, _ => fun h => h
    | .and t1 t2, ⟨h1, h2⟩ =>
      ble_and (thm_positive_monotone v1 v2 hv t1 h1) (thm_positive_monotone v1 v2 hv t2 h2)
    | .or t1 t2, ⟨h1, h2⟩ =>
      ble_or (thm_positive_monotone v1 v2 hv t1 h1) (thm_positive_monotone v1 v2 hv t2 h2)
    | .not _, h => False.elim h
    | .xor _ _, h => False.elim h
    | .kofn k ts, hts => by
      intro h
      have hcnt := thm_positiveList_count_mono v1 v2 hv ts hts
      unfold eval at h ⊢
      have hk : k ≤ evalCount v1 ts := of_decide_eq_true h
      exact decide_eq_true (Nat.le_trans hk hcnt)

  theorem thm_positiveList_count_mono (v1 v2 : Nat → Bool) (hv : ∀ i, ble (v1 i) (v2 i)) :
      ∀ ts, PositiveList ts → evalCount v1 ts ≤ evalCount v2 ts
    | [], _ => Nat.le_refl 0
    | t :: ts, ⟨ht, hts⟩ => by
      unfold evalCount
      have h1 := thm_positive_monotone v1 v2 hv t ht
      have hrest := thm_positiveList_count_mono v1 v2 hv ts hts
      cases he1 : eval v1 t with
      | false =>
        dsimp only [boolToNat]
        rw [Nat.zero_add]
        exact Nat.le_trans hrest (Nat.le_add_left _ _)
      | true =>
        rw [h1 he1]
        exact Nat.add_le_add_left hrest 1
end

/-! ### 100% Zero-Axiom De Morgan Dualization Theorem (including `k`-of-`n` Gates!) -/

mutual
  def dual : GFTree → GFTree
    | .be i => .be i
    | .const b => .const (!b)
    | .and t1 t2 => .or (dual t1) (dual t2)
    | .or t1 t2 => .and (dual t1) (dual t2)
    | .not t => .not (dual t)
    | .xor t1 t2 => .not (.xor (dual t1) (dual t2))
    | .kofn k ts => .kofn (ts.length + 1 - k) (dualList ts)

  def dualList : List GFTree → List GFTree
    | [] => []
    | t :: ts => dual t :: dualList ts
end

theorem evalCount_le_length (v : Nat → Bool) : ∀ ts, evalCount v ts ≤ ts.length
  | [] => Nat.le_refl 0
  | t :: ts => by
    unfold evalCount List.length
    have ih := evalCount_le_length v ts
    cases eval v t with
    | false =>
      dsimp only [boolToNat]
      rw [Nat.zero_add]
      exact Nat.le_trans ih (Nat.le_succ _)
    | true =>
      dsimp only [boolToNat]
      rw [Nat.add_comm 1 (evalCount v ts)]
      exact Nat.succ_le_succ ih

mutual
  /-- Well-formedness of `k`-of-`n` gates (`k ≤ n + 1`, so `n + 1 - k` never truncates at 0). -/
  def WellFormedKofN : GFTree → Prop
    | .be _ => True
    | .const _ => True
    | .and t1 t2 => WellFormedKofN t1 ∧ WellFormedKofN t2
    | .or t1 t2 => WellFormedKofN t1 ∧ WellFormedKofN t2
    | .not t => WellFormedKofN t
    | .xor t1 t2 => WellFormedKofN t1 ∧ WellFormedKofN t2
    | .kofn k ts => k ≤ ts.length + 1 ∧ WellFormedKofNList ts

  def WellFormedKofNList : List GFTree → Prop
    | [] => True
    | t :: ts => WellFormedKofN t ∧ WellFormedKofNList ts
end

mutual
  /-- **100% ZERO-AXIOM (`[]`) De Morgan Dualization Theorem for General Fault Trees**:
      For EVERY well-formed general fault tree `t` (including `AND`, `OR`, `NOT`, `XOR`, AND arbitrary
      `k`-of-`n` voting gates where `dual (kofn k ts) = kofn (n + 1 - k) (dual ts)`) and EVERY valuation `v`:
        `eval (fun i => !(v i)) (dual t) = !(eval v t)`! -/
  theorem thm_demorgan_dual (v : Nat → Bool) :
      ∀ t, WellFormedKofN t → eval (fun i => !(v i)) (dual t) = !(eval v t)
    | .be _, _ => rfl
    | .const _, _ => rfl
    | .and t1 t2, ⟨h1, h2⟩ => by
      unfold dual eval
      rw [thm_demorgan_dual v t1 h1, thm_demorgan_dual v t2 h2]
      cases eval v t1 <;> cases eval v t2 <;> rfl
    | .or t1 t2, ⟨h1, h2⟩ => by
      unfold dual eval
      rw [thm_demorgan_dual v t1 h1, thm_demorgan_dual v t2 h2]
      cases eval v t1 <;> cases eval v t2 <;> rfl
    | .not t, ht => by
      unfold dual eval
      rw [thm_demorgan_dual v t ht]
    | .xor t1 t2, ⟨h1, h2⟩ => by
      change (!(xor (eval (fun i => !v i) (dual t1)) (eval (fun i => !v i) (dual t2)))) =
             (!(xor (eval v t1) (eval v t2)))
      rw [thm_demorgan_dual v t1 h1, thm_demorgan_dual v t2 h2]
      cases eval v t1 <;> cases eval v t2 <;> rfl
    | .kofn k ts, ⟨hk, hts⟩ => by
      unfold dual eval
      have hsum := thm_demorgan_dualList_sum v ts hts
      have hle_len := evalCount_le_length v ts
      have hcomp : evalCount (fun i => !(v i)) (dualList ts) = ts.length - evalCount v ts :=
        Nat.eq_sub_of_add_eq hsum
      rw [hcomp]
      cases hdec : decide (k ≤ evalCount v ts) with
      | true =>
        have hk_le : k ≤ evalCount v ts := of_decide_eq_true hdec
        have hnot : ¬ (ts.length + 1 - k ≤ ts.length - evalCount v ts) := by
          intro hbad
          have h1 : ts.length + 1 ≤ (ts.length - evalCount v ts) + k := by
            have := Nat.add_le_add_right hbad k
            rwa [Nat.sub_add_cancel hk] at this
          have h2 : (ts.length - evalCount v ts) + k ≤ (ts.length - evalCount v ts) + evalCount v ts :=
            Nat.add_le_add_left hk_le _
          rw [Nat.sub_add_cancel hle_len] at h2
          exact Nat.not_succ_le_self ts.length (Nat.le_trans h1 h2)
        exact decide_eq_false hnot
      | false =>
        have hk_gt : ¬ (k ≤ evalCount v ts) := of_decide_eq_false hdec
        have hlt : evalCount v ts + 1 ≤ k := Nat.gt_of_not_le hk_gt
        have hok : ts.length + 1 - k ≤ ts.length - evalCount v ts := by
          apply Nat.le_sub_of_add_le
          have h1 : ts.length + 1 - k + (evalCount v ts + 1) ≤ ts.length + 1 - k + k :=
            Nat.add_le_add_left hlt _
          rw [Nat.sub_add_cancel hk] at h1
          exact Nat.le_of_succ_le_succ h1
        exact decide_eq_true hok

  theorem thm_demorgan_dualList_sum (v : Nat → Bool) :
      ∀ ts, WellFormedKofNList ts →
        evalCount (fun i => !(v i)) (dualList ts) + evalCount v ts = ts.length
    | [], _ => rfl
    | t :: ts, ⟨ht, hts⟩ => by
      unfold dualList evalCount List.length
      rw [thm_demorgan_dual v t ht]
      have ih := thm_demorgan_dualList_sum v ts hts
      cases eval v t with
      | false =>
        change (1 + evalCount (fun i => !v i) (dualList ts)) + (0 + evalCount v ts) = ts.length + 1
        rw [Nat.zero_add, Nat.add_comm 1, Nat.add_right_comm, ih]
      | true =>
        change (0 + evalCount (fun i => !v i) (dualList ts)) + (1 + evalCount v ts) = ts.length + 1
        rw [Nat.zero_add, Nat.add_comm 1, ← Nat.add_assoc, ih]
end

/-! ### 100% Zero-Axiom Exact `k`-of-`n` Boundary Collapses (`k = 0, 1, n, n + 1`) -/

private theorem decide_le_congr {k a b : Nat} (h : a = b) :
    decide (k ≤ a) = decide (k ≤ b) := by
  subst h; rfl

def evalOrList (v : Nat → Bool) : List GFTree → Bool
  | [] => false
  | t :: ts => eval v t || evalOrList v ts

def evalAndList (v : Nat → Bool) : List GFTree → Bool
  | [] => true
  | t :: ts => eval v t && evalAndList v ts

/-- **100% ZERO-AXIOM (`[]`) Exact `k`-of-`n` Gate Boundary Theorem**:
    1. `k = 0`: `eval v (kofn 0 ts) = true`,
    2. `k = 1`: `eval v (kofn 1 ts) = evalOrList v ts`,
    3. `k = ts.length`: `eval v (kofn ts.length ts) = evalAndList v ts`,
    4. `k > ts.length`: `eval v (kofn k ts) = false`! -/
theorem thm_kofn_boundaries (v : Nat → Bool) (ts : List GFTree) :
    eval v (.kofn 0 ts) = true ∧
    eval v (.kofn 1 ts) = evalOrList v ts ∧
    eval v (.kofn ts.length ts) = evalAndList v ts ∧
    (∀ k, ts.length < k → eval v (.kofn k ts) = false) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact decide_eq_true (Nat.zero_le _)
  · induction ts with
    | nil => rfl
    | cons t rest ih =>
      unfold eval evalCount evalOrList
      cases eval v t with
      | true =>
        exact decide_eq_true (Nat.le_add_right 1 _)
      | false =>
        exact Eq.trans (decide_le_congr (Nat.zero_add (evalCount v rest))) ih
  · induction ts with
    | nil => rfl
    | cons t rest ih =>
      unfold eval evalCount evalAndList List.length
      cases eval v t with
      | true =>
        have hstep : decide (rest.length + 1 ≤ 1 + evalCount v rest) =
                     decide (rest.length + 1 ≤ evalCount v rest + 1) :=
          decide_le_congr (Nat.add_comm 1 (evalCount v rest))
        have heq : decide (rest.length + 1 ≤ evalCount v rest + 1) = decide (rest.length ≤ evalCount v rest) := by
          cases h : decide (rest.length ≤ evalCount v rest) with
          | true => exact decide_eq_true (Nat.succ_le_succ (of_decide_eq_true h))
          | false => exact decide_eq_false (fun h1 => of_decide_eq_false h (Nat.le_of_succ_le_succ h1))
        exact Eq.trans (Eq.trans hstep heq) ih
      | false =>
        have hnot : ¬ (rest.length + 1 ≤ 0 + evalCount v rest) := by
          rw [Nat.zero_add]
          exact Nat.not_le_of_gt (Nat.lt_succ_of_le (evalCount_le_length v rest))
        exact decide_eq_false hnot
  · intro k hk
    unfold eval
    exact decide_eq_false (Nat.not_le_of_gt (Nat.lt_of_le_of_lt (evalCount_le_length v ts) hk))

#print axioms thm_positive_monotone
#print axioms thm_demorgan_dual
#print axioms thm_kofn_boundaries

end GeneralFaultTreeMetatheory
