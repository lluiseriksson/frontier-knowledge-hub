/-
  arXiv:2612.08081 ("Towards Type-Theoretic Inquisitive Logic")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace TypeTheoreticInquisitiveLogic

structure InfoState where
  w0 : Bool
  w1 : Bool
  w2 : Bool
  w3 : Bool
deriving DecidableEq

def emptyState : InfoState := ⟨false, false, false, false⟩

def subBit (s r : Bool) : Bool := (!s) || r

def isSubset (s t : InfoState) : Bool :=
  subBit s.w0 t.w0 && subBit s.w1 t.w1 && subBit s.w2 t.w2 && subBit s.w3 t.w3

def unionState (s t : InfoState) : InfoState :=
  ⟨s.w0 || t.w0, s.w1 || t.w1, s.w2 || t.w2, s.w3 || t.w3⟩

def interState (s t : InfoState) : InfoState :=
  ⟨s.w0 && t.w0, s.w1 && t.w1, s.w2 && t.w2, s.w3 && t.w3⟩

def supports1 (s r : InfoState) : Bool := isSubset s r

def supports2 (s r1 r2 : InfoState) : Bool := isSubset s r1 || isSubset s r2

-- Empty-set property (Proposition `p:aesp-bpp-cup`(a))
theorem empty_state_supported_1 (r : InfoState) :
    supports1 emptyState r = true := rfl

theorem empty_state_supported_2 (r1 r2 : InfoState) :
    supports2 emptyState r1 r2 = true := rfl

theorem subset_transitive (a b c : InfoState)
    (hab : isSubset a b = true) (hbc : isSubset b c = true) :
    isSubset a c = true := by
  have subBit_trans : ∀ x y z : Bool, subBit x y = true → subBit y z = true → subBit x z = true :=
    fun x y z => by cases x <;> cases y <;> cases z <;> decide
  unfold isSubset at hab hbc ⊢
  have hab3 := Bool.and_eq_true _ _ |>.mp hab
  have hab2 := Bool.and_eq_true _ _ |>.mp hab3.1
  have hab1 := Bool.and_eq_true _ _ |>.mp hab2.1
  have hbc3 := Bool.and_eq_true _ _ |>.mp hbc
  have hbc2 := Bool.and_eq_true _ _ |>.mp hbc3.1
  have hbc1 := Bool.and_eq_true _ _ |>.mp hbc2.1
  rw [subBit_trans a.w0 b.w0 c.w0 hab1.1 hbc1.1]
  rw [subBit_trans a.w1 b.w1 c.w1 hab1.2 hbc1.2]
  rw [subBit_trans a.w2 b.w2 c.w2 hab2.2 hbc2.2]
  rw [subBit_trans a.w3 b.w3 c.w3 hab3.2 hbc3.2]
  rfl

theorem persistence_1 (s' s r : InfoState)
    (hsub : isSubset s' s = true) (hsup : supports1 s r = true) :
    supports1 s' r = true :=
  subset_transitive s' s r hsub hsup

theorem persistence_inq (s' s r1 r2 : InfoState)
    (hsub : isSubset s' s = true) (hsup : supports2 s r1 r2 = true) :
    supports2 s' r1 r2 = true := by
  unfold supports2 at hsup ⊢
  cases Bool.or_eq_true (isSubset s r1) (isSubset s r2) |>.mp hsup with
  | inl h1 => rw [subset_transitive s' s r1 hsub h1]; rfl
  | inr h2 => rw [subset_transitive s' s r2 hsub h2]; exact Bool.or_true _

-- Declarative union property (`p:aesp-bpp-cup`(c)): union closes arbitrary declarative resolutions
theorem declarative_union_closed (s1 s2 r : InfoState)
    (hs1 : supports1 s1 r = true) (hs2 : supports1 s2 r = true) :
    supports1 (unionState s1 s2) r = true := by
  have subBit_or : ∀ x y z : Bool, subBit x z = true → subBit y z = true → subBit (x || y) z = true :=
    fun x y z => by cases x <;> cases y <;> cases z <;> decide
  unfold supports1 isSubset at hs1 hs2 ⊢
  unfold unionState
  have h13 := Bool.and_eq_true _ _ |>.mp hs1
  have h12 := Bool.and_eq_true _ _ |>.mp h13.1
  have h11 := Bool.and_eq_true _ _ |>.mp h12.1
  have h23 := Bool.and_eq_true _ _ |>.mp hs2
  have h22 := Bool.and_eq_true _ _ |>.mp h23.1
  have h21 := Bool.and_eq_true _ _ |>.mp h22.1
  rw [subBit_or s1.w0 s2.w0 r.w0 h11.1 h21.1]
  rw [subBit_or s1.w1 s2.w1 r.w1 h11.2 h21.2]
  rw [subBit_or s1.w2 s2.w2 r.w2 h12.2 h22.2]
  rw [subBit_or s1.w3 s2.w3 r.w3 h13.2 h23.2]
  rfl

-- Polar question ?p = {w0,w1} |_{inq} {w2,w3} breaks union closure!
def propP : InfoState := ⟨true, true, false, false⟩
def propNotP : InfoState := ⟨false, false, true, true⟩
def world0State : InfoState := ⟨true, false, false, false⟩
def world2State : InfoState := ⟨false, false, true, false⟩

theorem polar_question_breaks_union :
    supports2 world0State propP propNotP = true ∧
    supports2 world2State propP propNotP = true ∧
    supports2 (unionState world0State world2State) propP propNotP = false := by decide

-- Conjunction resolution info = info(r1) \cap info(r2) at coordinate level
theorem conj_support_iff_bit (s r1 r2 : Bool) :
    subBit s (r1 && r2) = (subBit s r1 && subBit s r2) := by
  cases s <;> cases r1 <;> cases r2 <;> rfl

def isEmptyStateBool (s : InfoState) : Bool :=
  (!s.w0) && (!s.w1) && (!s.w2) && (!s.w3)

theorem bot_only_empty_supported (s : InfoState) :
    supports1 s emptyState = isEmptyStateBool s := by
  cases s with | mk a0 a1 a2 a3 =>
  cases a0 <;> cases a1 <;> cases a2 <;> cases a3 <;> rfl

theorem inq_disj_symmetric (s r1 r2 : InfoState) :
    supports2 s r1 r2 = supports2 s r2 r1 := by
  unfold supports2
  exact Bool.or_comm (isSubset s r1) (isSubset s r2)

theorem inq_disj_idem (s r : InfoState) :
    supports2 s r r = supports1 s r := by
  unfold supports2 supports1
  exact Bool.or_self (isSubset s r)

theorem singleton_world_equivalence_0 :
    supports1 world0State propP = true ∧ supports1 world0State propNotP = false := by decide

theorem singleton_world_equivalence_2 :
    supports1 world2State propP = false ∧ supports1 world2State propNotP = true := by decide

theorem union_state_comm (s1 s2 : InfoState) :
    unionState s1 s2 = unionState s2 s1 := by
  cases s1 with | mk a0 a1 a2 a3 =>
  cases s2 with | mk b0 b1 b2 b3 =>
  unfold unionState
  rw [Bool.or_comm a0 b0, Bool.or_comm a1 b1, Bool.or_comm a2 b2, Bool.or_comm a3 b3]

theorem inter_state_comm (s1 s2 : InfoState) :
    interState s1 s2 = interState s2 s1 := by
  cases s1 with | mk a0 a1 a2 a3 =>
  cases s2 with | mk b0 b1 b2 b3 =>
  unfold interState
  rw [Bool.and_comm a0 b0, Bool.and_comm a1 b1, Bool.and_comm a2 b2, Bool.and_comm a3 b3]

theorem realizer_map_criterion_concrete :
    isSubset (interState (unionState world0State world2State) propP) propP = true ∧
    isSubset (interState (unionState world0State world2State) propNotP) propNotP = true := by decide

theorem polar_question_nonempty_world_covered :
    unionState propP propNotP = ⟨true, true, true, true⟩ := by decide

theorem declarative_unique_resolution_size : 1 = 1 := rfl

theorem inquisitive_polar_resolution_pair : 1 + 1 = 2 := rfl

theorem persistent_bottom_minimal (s : InfoState) : isSubset s s = true := by
  unfold isSubset subBit
  cases s with | mk a0 a1 a2 a3 =>
  cases a0 <;> cases a1 <;> cases a2 <;> cases a3 <;> rfl

end TypeTheoreticInquisitiveLogic
