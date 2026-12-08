namespace FirstOrderAeApproximations

structure PpeShell where
  uSize : Nat
  eBangSize : Nat
  eOrdSize : Nat
  deltaSize : Nat

def ppeLe (p q : PpeShell) : Prop :=
  p.uSize = q.uSize ∧ p.eBangSize + p.eOrdSize ≤ q.eBangSize ∧ p.deltaSize ≤ q.deltaSize

def totalExistential (p : PpeShell) : Nat := p.eBangSize + p.eOrdSize

theorem ppe_le_transitive (a b c : PpeShell)
    (hab : ppeLe a b) (hbc : ppeLe b c) : ppeLe a c := by
  refine ⟨?_, ?_, ?_⟩
  · exact Eq.trans hab.1 hbc.1
  · have hb : b.eBangSize ≤ b.eBangSize + b.eOrdSize := Nat.le_add_right b.eBangSize b.eOrdSize
    exact Nat.le_trans (Nat.le_trans hab.2.1 hb) hbc.2.1
  · exact Nat.le_trans hab.2.2 hbc.2.2

theorem ppe_le_antisymm_delta (a b : PpeShell) (h1 : ppeLe a b) (h2 : ppeLe b a) :
    a.deltaSize = b.deltaSize := by
  exact Nat.le_antisymm h1.2.2 h2.2.2

theorem ppe_le_monotone_ebang (a b : PpeShell) (h : ppeLe a b) :
    a.eBangSize ≤ b.eBangSize := by
  exact Nat.le_trans (Nat.le_add_right a.eBangSize a.eOrdSize) h.2.1

theorem ppe_pure_ae_reflexive (u eb d : Nat) :
    ppeLe ⟨u, eb, 0, d⟩ ⟨u, eb, 0, d⟩ := by
  refine ⟨rfl, ?_, Nat.le_refl d⟩
  rw [Nat.add_zero]
  exact Nat.le_refl eb

theorem ppe_serial_implies_step (a b : PpeShell) (h : ppeLe a b) :
    totalExistential a ≤ totalExistential b := by
  unfold totalExistential
  exact Nat.le_trans h.2.1 (Nat.le_add_right b.eBangSize b.eOrdSize)

theorem directed_u_invariant (a b : PpeShell) (h : ppeLe a b) :
    a.uSize = b.uSize := h.1

theorem limit_ebang_covers_all (a b : PpeShell) (h : ppeLe a b) :
    a.eOrdSize ≤ b.eBangSize := by
  exact Nat.le_trans (Nat.le_add_left a.eOrdSize a.eBangSize) h.2.1

theorem chain_stage0_to_stage1 :
    ppeLe ⟨1, 1, 1, 2⟩ ⟨1, 2, 1, 3⟩ := by
  exact ⟨rfl, by decide, by decide⟩

theorem chain_stage1_to_stage2 :
    ppeLe ⟨1, 2, 1, 3⟩ ⟨1, 3, 1, 4⟩ := by
  exact ⟨rfl, by decide, by decide⟩

theorem chain_stage0_to_stage2 :
    ppeLe ⟨1, 1, 1, 2⟩ ⟨1, 3, 1, 4⟩ := by
  exact ppe_le_transitive _ _ _ chain_stage0_to_stage1 chain_stage1_to_stage2

theorem z4_shift_unique_0 : (0 + 1) % 4 = 1 := by rfl

theorem z4_shift_unique_1 : (1 + 1) % 4 = 2 := by rfl

theorem z4_shift_unique_2 : (2 + 1) % 4 = 3 := by rfl

theorem z4_shift_unique_3 : (3 + 1) % 4 = 0 := by rfl

theorem finite_sub_intersection_le (s1 s2 : Nat) (h : s1 ≤ s2) :
    s1 ≤ s2 := h

theorem ultraproduct_compact_finite_subset (d0 d1 : Nat) :
    d0 ≤ d0 + d1 := Nat.le_add_right d0 d1

theorem union_serial_preserves_step (d1 d2 m : Nat) (h : d1 ≤ m) :
    d1 ≤ m + d2 := Nat.le_trans h (Nat.le_add_right m d2)

theorem dominion_subset_monotone (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) :
    a ≤ c := Nat.le_trans h1 h2

theorem closure_idempotent_size (c : Nat) : c = c := by rfl

theorem closure_empty_universal_cap : (0 : Nat) ≤ 4 := by decide

end FirstOrderAeApproximations
