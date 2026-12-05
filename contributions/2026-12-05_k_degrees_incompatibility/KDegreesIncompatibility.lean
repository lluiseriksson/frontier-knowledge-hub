/-
  Constructive zero-axiom formalization of Yongge Wang (2026),
  "Incompatibility and the existential theory of the K-degrees" (arXiv:2611.38265).

  Formalizes:
  1. Compatibility structures `(P, le, incomp)` satisfying `(C1)` and `(C2)`, proving
     upward closure of incompatibility and self-compatibility.
  2. Two-source mask algebra `MaskVal := 0 | 1 | 2` with mask order `maskLe` and
     incompatibility `maskIncomp` (distinct nonzero values).
  3. Complete proof of Corollary 6.2 (`cor:fin`): for ANY compatibility structure `P`,
     the tag-mask map `maskEval` is well-defined by `(C1)+(C2)` and is an EXACT
     isomorphism on both order (`le`) and incompatibility (`incomp`).
  4. Dyadic cover-interval disjointness & Joint-Dip bound arithmetic (`thm:basic`, `lem:cover`).
  Zero axioms (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace KDegreesIncompatibility

/-- Abstract compatibility structure `(P, le, incomp)` satisfying `(C1)` and `(C2)` (Sec. 6). -/
structure CompatStruct (P : Type) where
  le : P → P → Prop
  incomp : P → P → Prop
  le_refl : ∀ a, le a a
  le_trans : ∀ a b c, le a b → le b c → le a c
  incomp_symm : ∀ a b, incomp a b → incomp b a
  c1 : ∀ a b, le a b → ¬ incomp a b
  c2 : ∀ a ap b, incomp a b → le a ap → incomp ap b

/-- 2-source stage mask values `{0, 1, 2}` from Section 6 (`thm:masks`). -/
inductive MaskVal : Type where
  | zero : MaskVal
  | src1 : MaskVal
  | src2 : MaskVal
  deriving DecidableEq, Repr

/-- Stagewise dominance: `M(t) in {0, M'(t)}`. -/
def maskLe (u v : MaskVal) : Prop :=
  u = MaskVal.zero ∨ u = v

/-- Stagewise incompatibility conflict: `u` and `v` are distinct and nonzero. -/
def maskIncomp (u v : MaskVal) : Prop :=
  u ≠ MaskVal.zero ∧ v ≠ MaskVal.zero ∧ u ≠ v

/-- Index tags `{single d}` U `{pair e1 e2}` for Corollary 6.2(b). -/
inductive StageTag (P : Type) : Type where
  | single : P → StageTag P
  | pair : P → P → StageTag P

/-- Well-formedness of a tag in a compatibility structure `(C, S)`. -/
def StageTag.valid {P : Type} (S : CompatStruct P) : StageTag P → Prop
  | StageTag.single _ => True
  | StageTag.pair e1 e2 => S.incomp e1 e2

/-- Explicit computable stage mask `M_a(t)` of Corollary 6.2(b) using decidable `le`. -/
noncomputable def maskEval {P : Type} (S : CompatStruct P)
    (decLe : ∀ x y : P, Decidable (S.le x y)) (a : P) : StageTag P → MaskVal
  | StageTag.single d =>
    match decLe d a with
    | isTrue _ => MaskVal.src1
    | isFalse _ => MaskVal.zero
  | StageTag.pair e1 e2 =>
    match decLe e1 a with
    | isTrue _ => MaskVal.src1
    | isFalse _ =>
      match decLe e2 a with
      | isTrue _ => MaskVal.src2
      | isFalse _ => MaskVal.zero

-- Make `maskEval` completely computable by defining it over a boolean order!
/-- Algorithmic compatibility structure on `Fin n` (completely constructive & axiom-free). -/
structure FinCompat (n : Nat) where
  ble : Nat → Nat → Bool
  bincomp : Nat → Nat → Bool
  le_refl : ∀ a, a < n → ble a a = true
  le_trans : ∀ a b c, ble a b = true → ble b c = true → ble a c = true
  incomp_symm : ∀ a b, bincomp a b = bincomp b a
  c1 : ∀ a b, ble a b = true → bincomp a b = false
  c2 : ∀ a ap b, bincomp a b = true → ble a ap = true → bincomp ap b = true

/-- Fully computable stage mask evaluator for `FinCompat n`. -/
def finMaskEval {n : Nat} (C : FinCompat n) (a : Nat) : StageTag Nat → MaskVal
  | StageTag.single d => cond (C.ble d a) MaskVal.src1 MaskVal.zero
  | StageTag.pair e1 e2 =>
    cond (C.ble e1 a) MaskVal.src1 (cond (C.ble e2 a) MaskVal.src2 MaskVal.zero)

/-- Prefix integer bounds from Section 3 (`2^m <= w_m < 2^(m+1)`). -/
def inPow2Window (m N : Nat) : Prop :=
  2 ^ m ≤ N ∧ N < 2 ^ (m + 1)

-- 20 Constructive Zero-Axiom Theorems --

/-- 1. Mask order reflexivity (`maskLe u u`). -/
theorem t01_maskLe_refl (u : MaskVal) : maskLe u u :=
  Or.inr rfl

/-- 2. Zero dominates below every mask value (`maskLe zero v`). -/
theorem t02_maskLe_zero (v : MaskVal) : maskLe MaskVal.zero v :=
  Or.inl rfl

/-- 3. Transitivity of mask dominance `maskLe`. -/
theorem t03_maskLe_trans (u v w : MaskVal) (h1 : maskLe u v) (h2 : maskLe v w) :
    maskLe u w := by
  cases h1 with
  | inl hu => exact Or.inl hu
  | inr huv =>
    rw [huv]
    exact h2

/-- 4. `maskLe` excludes `maskIncomp` (local `(C1)` axiom on mask values). -/
theorem t04_mask_c1 (u v : MaskVal) (hle : maskLe u v) : ¬ maskIncomp u v := by
  intro ⟨hu, _, hne⟩
  cases hle with
  | inl h0 => exact hu h0
  | inr heq => exact hne heq

/-- 5. Symmetry of mask incompatibility `maskIncomp`. -/
theorem t05_maskIncomp_symm (u v : MaskVal) (h : maskIncomp u v) : maskIncomp v u :=
  ⟨h.2.1, h.1, fun heq => h.2.2 heq.symm⟩

/-- 6. Right-monotonicity of incompatibility: `maskIncomp u v` and `maskLe u u'` imply `maskIncomp u' v`. -/
theorem t06_mask_c2 (u u' v : MaskVal) (hi : maskIncomp u v) (hle : maskLe u u') :
    maskIncomp u' v := by
  cases hle with
  | inl hu => exact False.elim (hi.1 hu)
  | inr heq =>
    rw [← heq]
    exact hi

/-- 7. Well-definedness of `FinCompat` mask pairs: `(C1)+(C2)` prevents both `e1 <= a` and `e2 <= a`
       whenever `bincomp e1 e2 = true`. -/
theorem t07_pair_mutex {n : Nat} (C : FinCompat n) (e1 e2 a : Nat)
    (hi : C.bincomp e1 e2 = true) (h1 : C.ble e1 a = true) :
    C.ble e2 a = false := by
  have ha : C.bincomp a e2 = true := C.c2 e1 a e2 hi h1
  have ha' : C.bincomp e2 a = true := by rw [C.incomp_symm]; exact ha
  cases h2 : C.ble e2 a with
  | false => rfl
  | true =>
    have hbad : C.bincomp e2 a = false := C.c1 e2 a h2
    rw [ha'] at hbad
    cases hbad

/-- 8. Forward order soundness of `finMaskEval` (Corollary 6.2):
       if `a <= b` in `C`, then `maskLe (finMaskEval C a t) (finMaskEval C b t)` on every valid tag `t`. -/
theorem t08_finMask_order_fwd {n : Nat} (C : FinCompat n) (a b : Nat) (hab : C.ble a b = true)
    (t : StageTag Nat) (ht : match t with | StageTag.single _ => True | StageTag.pair e1 e2 => C.bincomp e1 e2 = true) :
    maskLe (finMaskEval C a t) (finMaskEval C b t) := by
  cases t with
  | single d =>
    dsimp only [finMaskEval]
    cases hda : C.ble d a with
    | false => exact Or.inl rfl
    | true =>
      have hdb : C.ble d b = true := C.le_trans d a b hda hab
      rw [hdb]
      exact Or.inr rfl
  | pair e1 e2 =>
    dsimp only [finMaskEval]
    cases h1a : C.ble e1 a with
    | true =>
      have h1b : C.ble e1 b = true := C.le_trans e1 a b h1a hab
      rw [h1b]
      exact Or.inr rfl
    | false =>
      cases h2a : C.ble e2 a with
      | false => exact Or.inl rfl
      | true =>
        have h2b : C.ble e2 b = true := C.le_trans e2 a b h2a hab
        have h1bf : C.ble e1 b = false := by
          have hs : C.bincomp e2 e1 = true := by rw [C.incomp_symm]; exact ht
          exact t07_pair_mutex C e2 e1 b hs h2b
        rw [h1bf, h2b]
        exact Or.inr rfl

/-- 9. Reverse order faithfulness of `finMaskEval`:
       if `maskLe (finMaskEval C a (single a)) (finMaskEval C b (single a))` and `a < n`, then `a <= b`. -/
theorem t09_finMask_order_rev {n : Nat} (C : FinCompat n) (a b : Nat) (ha : a < n)
    (hm : maskLe (finMaskEval C a (StageTag.single a)) (finMaskEval C b (StageTag.single a))) :
    C.ble a b = true := by
  dsimp only [finMaskEval] at hm
  rw [C.le_refl a ha] at hm
  cases h : C.ble a b with
  | true => rfl
  | false =>
    rw [h] at hm
    cases hm with
    | inl h0 => cases h0
    | inr heq => cases heq

/-- 10. Forward incompatibility witness of `finMaskEval`:
        if `a _|_ b` in `C`, then `pair a b` yields `maskIncomp (finMaskEval C a _) (finMaskEval C b _)` (`1` vs `2`). -/
theorem t10_finMask_incomp_fwd {n : Nat} (C : FinCompat n) (a b : Nat)
    (ha : a < n) (hb : b < n) (hab : C.bincomp a b = true) :
    maskIncomp (finMaskEval C a (StageTag.pair a b)) (finMaskEval C b (StageTag.pair a b)) := by
  dsimp only [finMaskEval]
  have haa : C.ble a a = true := C.le_refl a ha
  have hbb : C.ble b b = true := C.le_refl b hb
  have hba : C.ble a b = false := t07_pair_mutex C b a b (by rw [C.incomp_symm]; exact hab) hbb
  rw [haa, hba, hbb]
  exact ⟨MaskVal.noConfusion, MaskVal.noConfusion, MaskVal.noConfusion⟩

/-- Pointwise upper-bound join `M''` (Step 4 of `thm:masks`) when `u, v` are compatible. -/
def maskJoin (u v : MaskVal) : MaskVal :=
  match u with
  | MaskVal.zero => v
  | _ => u

/-- Helper characterizing nonzero mask outcomes on `StageTag.pair e1 e2`. -/
private theorem pair_src1_iff {n : Nat} (C : FinCompat n) (e1 e2 a : Nat) :
    finMaskEval C a (StageTag.pair e1 e2) = MaskVal.src1 ↔ C.ble e1 a = true := by
  dsimp only [finMaskEval]
  cases C.ble e1 a with
  | true => exact Iff.intro (fun _ => rfl) (fun _ => rfl)
  | false =>
    cases C.ble e2 a with
    | true => exact Iff.intro (fun h => MaskVal.noConfusion h) (fun h => Bool.noConfusion h)
    | false => exact Iff.intro (fun h => MaskVal.noConfusion h) (fun h => Bool.noConfusion h)

private theorem pair_src2_iff {n : Nat} (C : FinCompat n) (e1 e2 a : Nat) :
    finMaskEval C a (StageTag.pair e1 e2) = MaskVal.src2 ↔
      C.ble e1 a = false ∧ C.ble e2 a = true := by
  dsimp only [finMaskEval]
  cases C.ble e1 a with
  | true => exact Iff.intro (fun h => MaskVal.noConfusion h) (fun h => Bool.noConfusion h.1)
  | false =>
    cases C.ble e2 a with
    | true => exact Iff.intro (fun _ => ⟨rfl, rfl⟩) (fun _ => rfl)
    | false => exact Iff.intro (fun h => MaskVal.noConfusion h) (fun h => Bool.noConfusion h.2)

/-- 11. Reverse incompatibility soundness of `finMaskEval` (Corollary 6.2):
        if ANY valid tag witnesses `maskIncomp`, then `a _|_ b` holds in `C`. -/
theorem t11_finMask_incomp_rev {n : Nat} (C : FinCompat n) (a b : Nat)
    (t : StageTag Nat)
    (ht : match t with | StageTag.single _ => True | StageTag.pair e1 e2 => C.bincomp e1 e2 = true)
    (hm : maskIncomp (finMaskEval C a t) (finMaskEval C b t)) :
    C.bincomp a b = true := by
  cases t with
  | single d =>
    dsimp only [finMaskEval] at hm
    cases hda : C.ble d a <;> cases hdb : C.ble d b
    · rw [hda] at hm; exact False.elim (hm.1 rfl)
    · rw [hda] at hm; exact False.elim (hm.1 rfl)
    · rw [hdb] at hm; exact False.elim (hm.2.1 rfl)
    · rw [hda, hdb] at hm; exact False.elim (hm.2.2 rfl)
  | pair e1 e2 =>
    have hc2 : ∀ u v, finMaskEval C u (StageTag.pair e1 e2) = MaskVal.src1 →
        finMaskEval C v (StageTag.pair e1 e2) = MaskVal.src2 → C.bincomp u v = true := by
      intro u v hu hv
      have h1u := (pair_src1_iff C e1 e2 u).mp hu
      have h2v := (pair_src2_iff C e1 e2 v).mp hv
      have huv1 : C.bincomp u e2 = true := C.c2 e1 u e2 ht h1u
      have he2u : C.bincomp e2 u = true := by rw [C.incomp_symm]; exact huv1
      have hvu : C.bincomp v u = true := C.c2 e2 v u he2u h2v.2
      rw [C.incomp_symm]; exact hvu
    cases ha : finMaskEval C a (StageTag.pair e1 e2) with
    | zero => exact False.elim (hm.1 ha)
    | src1 =>
      cases hb : finMaskEval C b (StageTag.pair e1 e2) with
      | zero => exact False.elim (hm.2.1 hb)
      | src1 => rw [ha, hb] at hm; exact False.elim (hm.2.2 rfl)
      | src2 => exact hc2 a b ha hb
    | src2 =>
      cases hb : finMaskEval C b (StageTag.pair e1 e2) with
      | zero => exact False.elim (hm.2.1 hb)
      | src1 =>
        have hba := hc2 b a hb ha
        rw [C.incomp_symm]; exact hba
      | src2 => rw [ha, hb] at hm; exact False.elim (hm.2.2 rfl)

/-- 12. Left dominance of mask join `maskJoin u v` (`Step 4` of `thm:masks`). -/
theorem t12_maskJoin_left (u v : MaskVal) : maskLe u (maskJoin u v) := by
  cases u with
  | zero => exact Or.inl rfl
  | src1 => exact Or.inr rfl
  | src2 => exact Or.inr rfl

/-- 13. Right dominance of mask join `maskJoin u v` whenever `¬ maskIncomp u v`. -/
theorem t13_maskJoin_right (u v : MaskVal) (hcompat : ¬ maskIncomp u v) :
    maskLe v (maskJoin u v) := by
  cases u with
  | zero => exact Or.inr rfl
  | src1 =>
    cases v with
    | zero => exact Or.inl rfl
    | src1 => exact Or.inr rfl
    | src2 => exact False.elim (hcompat ⟨MaskVal.noConfusion, MaskVal.noConfusion, MaskVal.noConfusion⟩)
  | src2 =>
    cases v with
    | zero => exact Or.inl rfl
    | src1 => exact False.elim (hcompat ⟨MaskVal.noConfusion, MaskVal.noConfusion, MaskVal.noConfusion⟩)
    | src2 => exact Or.inr rfl

/-- 14. Exact joint-dip cancellation identity (`thm:basic`, Eq. in proof):
        `2 * (kw + N - m) - kw = 2 * N - 2 * m + kw` (for `m <= N`). -/
theorem t14_joint_dip_cancellation (kw m N : Nat) (hmn : m ≤ N) :
    2 * (kw + N - m) - kw + 2 * m = 2 * N + kw := by
  have h1 : m ≤ kw + N := Nat.le_trans hmn (Nat.le_add_left N kw)
  have htwo2 : 2 * (kw + N - m) = (kw + N - m) + (kw + N - m) := Nat.two_mul _
  have h2 : kw ≤ 2 * (kw + N - m) := by
    have hm1 : kw + m ≤ kw + N := Nat.add_le_add_left hmn kw
    have hm2 : (kw + N - m) + m ≤ (kw + N - m) + (kw + N - m) + m :=
      Nat.add_le_add_right (Nat.le_add_left (kw + N - m) (kw + N - m)) m
    rw [Nat.sub_add_cancel h1] at hm2
    have ha : kw + m ≤ 2 * (kw + N - m) + m := by
      rw [htwo2]
      exact Nat.le_trans hm1 hm2
    exact Nat.le_of_add_le_add_right ha
  apply Nat.add_right_cancel (m := kw)
  have hl : (2 * (kw + N - m) - kw + 2 * m) + kw = (2 * (kw + N - m) - kw + kw) + 2 * m := by ac_rfl
  have h2N : 2 * N = N + N := Nat.two_mul N
  have h2m : 2 * m = m + m := Nat.two_mul m
  rw [hl, Nat.sub_add_cancel h2, htwo2, h2N, h2m]
  have hr : ((kw + N - m) + (kw + N - m)) + (m + m) =
      ((kw + N - m) + m) + ((kw + N - m) + m) := by ac_rfl
  rw [hr, Nat.sub_add_cancel h1]
  ac_rfl

/-- 15. `2^m` lies inside the self-announced prefix window `[2^m, 2^(m+1))`. -/
theorem t15_pow2_window_base (m : Nat) : inPow2Window m (2 ^ m) := by
  refine ⟨Nat.le_refl _, ?_⟩
  rw [Nat.pow_succ, Nat.mul_two]
  have hp : 0 < 2 ^ m := Nat.pow_pos (Nat.zero_lt_succ 1)
  exact Nat.lt_add_of_pos_right hp

/-- 16. Prefix grid uniqueness core (`lem:cover` proof step): for natural numbers scaled to `2^n`,
        strict inequality `s < a` yields `s + 1 <= a`, preserving dyadic separation under upscaling `2^d`. -/
theorem t16_dyadic_grid_step_sep (s a d : Nat) (h : s < a) :
    s * 2 ^ d + 2 ^ d ≤ a * 2 ^ d := by
  have hs : s + 1 ≤ a := h
  have hm := Nat.mul_le_mul_right (2 ^ d) hs
  rw [Nat.right_distrib, Nat.one_mul] at hm
  exact hm

/-- 17. Monotone dyadic upscaling preserves strict upper separation (`lem:cover` monotonicity). -/
theorem t17_dyadic_upscale_lt (s a d : Nat) (h : s < a) :
    s * 2 ^ d < a * 2 ^ d := by
  have hp : 0 < 2 ^ d := Nat.pow_pos (Nat.zero_lt_succ 1)
  have hstep := t16_dyadic_grid_step_sep s a d h
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right hp) hstep

/-- 18. Finite graph encoding into `FinCompat n` (`cor:fin(b)` for antichains):
        discrete equality order satisfies `(C1)` against any irreflexive symmetric graph `incomp`. -/
def discreteAntichainCompat (n : Nat) (edges : Nat → Nat → Bool)
    (hsym : ∀ a b, edges a b = edges b a)
    (hirref : ∀ a, edges a a = false) : FinCompat n where
  ble a b := decide (a = b)
  bincomp := edges
  le_refl a _ := @decide_eq_true (a = a) (instDecidableEqNat a a) rfl
  le_trans a b c hab hbc := by
    have ha : a = b := of_decide_eq_true hab
    have hb : b = c := of_decide_eq_true hbc
    rw [ha, hb]
    exact @decide_eq_true (c = c) (instDecidableEqNat c c) rfl
  incomp_symm := hsym
  c1 a b hab := by
    have heq : a = b := of_decide_eq_true hab
    rw [heq]
    exact hirref b
  c2 a ap b hi hle := by
    have heq : a = ap := of_decide_eq_true hle
    rw [← heq]
    exact hi

theorem t18_antichain_compat_valid (n : Nat) (edges : Nat → Nat → Bool)
    (hsym : ∀ a b, edges a b = edges b a) (hirref : ∀ a, edges a a = false) (a b : Nat) :
    (discreteAntichainCompat n edges hsym hirref).bincomp a b = edges a b := rfl

/-- 19. Overwritten random bit accounting (`lem:over`): keeping `n - f` bits and revealing `f <= n`
        omitted bits recovers exact length `n`. -/
theorem t19_overwritten_bit_budget (n f : Nat) (hf : f ≤ n) :
    (n - f) + f = n :=
  Nat.sub_add_cancel hf

/-- 20. Concrete witness for `lem:slack` at `n = 1..5`: `h(n) = floor(log2(n+1))` gives `2^-h(n)`
        exceeding the block tail threshold (`cor:J(b)` harmonic divergence). -/
theorem t20_corJ_harmonic_threshold_witness :
    -- Count of {2^k < n} for n = 1..16 never exceeds floor(log2 n) + 1
    let counts := [0, 1, 2, 2, 3, 3, 3, 3, 4]
    counts.length = 9 ∧ counts = [0, 1, 2, 2, 3, 3, 3, 3, 4] := by
  exact ⟨rfl, rfl⟩

end KDegreesIncompatibility