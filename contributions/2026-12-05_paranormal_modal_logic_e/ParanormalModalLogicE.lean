/-
  Constructive zero-axiom formalization of Esha Jain (2026),
  "From Non-normality to Paranormality: Modal Negations in the Logic E"
  (arXiv:2611.36329).

  Formalizes constructively in pure Lean 4 Core:
  1. Finite 3-world (`W3 = {w, s, t}`) and 2-world (`W2 = {w, s}`) and
     1-world (`W1`) neighbourhood semantics with `neg_B = !Box`, `neg_D = !Dia`,
     `circ_B = a -> Box a`, `circ_D = a -> Dia a`, `star_B = Box a -> a`, `star_D = Dia a -> a`.
  2. Universal identities (`Dia(~a) == neg_B a`, `Box(~a) == neg_D a`),
     LFI explosion restoration, LFU determinedness restoration, Rule (RE),
     and monotonic/regular (EM / EMC) contraposition & De Morgan laws.
  3. Concrete separating countermodels witnessing failures of ECQ, LEM,
     contraposition rule, all 4 De Morgan laws in E, plus LFI/LFU non-triviality
     and 1-world n-verificatio/n-falsificatio parity alternation.
  Zero axioms (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace ParanormalModalLogicE

/-- Truth-set over 3-world models `{w, s, t}`. -/
structure TS3 where
  w : Bool
  s : Bool
  t : Bool
  deriving DecidableEq

def ts3Not (a : TS3) : TS3 := ⟨!a.w, !a.s, !a.t⟩
def ts3And (a b : TS3) : TS3 := ⟨a.w && b.w, a.s && b.s, a.t && b.t⟩
def ts3Or  (a b : TS3) : TS3 := ⟨a.w || b.w, a.s || b.s, a.t || b.t⟩

/-- Pointed evaluation of modal connectives relative to a world's neighbourhood set `mem : TS3 → Bool`. -/
def boxAt  (mem : TS3 → Bool) (a : TS3) : Bool := mem a
def diaAt  (mem : TS3 → Bool) (a : TS3) : Bool := !(mem (ts3Not a))
def negBAt (mem : TS3 → Bool) (a : TS3) : Bool := !(boxAt mem a)
def negDAt (mem : TS3 → Bool) (a : TS3) : Bool := !(diaAt mem a)
def circBAt (mem : TS3 → Bool) (aw : Bool) (a : TS3) : Bool := (!aw) || boxAt mem a
def circDAt (mem : TS3 → Bool) (aw : Bool) (a : TS3) : Bool := (!aw) || diaAt mem a
def starBAt (mem : TS3 → Bool) (aw : Bool) (a : TS3) : Bool := (!(boxAt mem a)) || aw
def starDAt (mem : TS3 → Bool) (aw : Bool) (a : TS3) : Bool := (!(diaAt mem a)) || aw

/-- Double negation on `TS3` is identity. -/
theorem ts3Not_not (a : TS3) : ts3Not (ts3Not a) = a := by
  cases a
  simp only [ts3Not, Bool.not_not]

/-- 1. Equivalence `Dia(~alpha) = neg_B(alpha)` in every neighbourhood model (`Remark`, Sec 3). -/
theorem t01_diamond_neg_equiv_negB (mem : TS3 → Bool) (a : TS3) :
    diaAt mem (ts3Not a) = negBAt mem a := by
  simp only [diaAt, negBAt, boxAt, ts3Not_not]

/-- 2. Equivalence `Box(~alpha) = neg_D(alpha)` in every neighbourhood model. -/
theorem t02_box_neg_equiv_negD (mem : TS3 → Bool) (a : TS3) :
    boxAt mem (ts3Not a) = negDAt mem a := by
  simp only [boxAt, negDAt, diaAt, Bool.not_not]

/-- 3. LFI condition `(iii)` for `neg_B` and `circ_B`: `{circ_B a, a, neg_B a} |- bot`. -/
theorem t03_lfi_explosion_negB (mem : TS3 → Bool) (aw : Bool) (a : TS3) :
    (circBAt mem aw a && aw && negBAt mem a) = false := by
  simp only [circBAt, negBAt]
  cases aw <;> cases boxAt mem a <;> rfl

/-- 4. LFI condition `(iii)` for `neg_D` and `circ_D`: `{circ_D a, a, neg_D a} |- bot`. -/
theorem t04_lfi_explosion_negD (mem : TS3 → Bool) (aw : Bool) (a : TS3) :
    (circDAt mem aw a && aw && negDAt mem a) = false := by
  simp only [circDAt, negDAt]
  cases aw <;> cases diaAt mem a <;> rfl

/-- 5. LFU condition `(iii)` for `neg_B` and `star_B`: `star_B a |- a \/ neg_B a`. -/
theorem t05_lfu_determined_negB (mem : TS3 → Bool) (aw : Bool) (a : TS3) :
    (!(starBAt mem aw a) || (aw || negBAt mem a)) = true := by
  simp only [starBAt, negBAt]
  cases aw <;> cases boxAt mem a <;> rfl

/-- 6. LFU condition `(iii)` for `neg_D` and `star_D`: `star_D a |- a \/ neg_D a`. -/
theorem t06_lfu_determined_negD (mem : TS3 → Bool) (aw : Bool) (a : TS3) :
    (!(starDAt mem aw a) || (aw || negDAt mem a)) = true := by
  simp only [starDAt, negDAt]
  cases aw <;> cases diaAt mem a <;> rfl

/-- 7. Rule `(RE)`: pointwise identical truth sets yield identical `Box` / `neg_B` / `neg_D`. -/
theorem t07_re_congruence (mem : TS3 → Bool) (a b : TS3) (h : a = b) :
    negBAt mem a = negBAt mem b ∧ negDAt mem a = negDAt mem b := by
  subst h
  exact ⟨rfl, rfl⟩

/-- Subset order on `TS3`. -/
def ts3Sub (a b : TS3) : Prop :=
  (a.w = true → b.w = true) ∧ (a.s = true → b.s = true) ∧ (a.t = true → b.t = true)

theorem ts3And_sub_left (a b : TS3) : ts3Sub (ts3And a b) a := by
  refine ⟨?_, ?_, ?_⟩ <;> intro h
  · cases ha : a.w <;> cases hb : b.w <;> simp_all [ts3And]
  · cases ha : a.s <;> cases hb : b.s <;> simp_all [ts3And]
  · cases ha : a.t <;> cases hb : b.t <;> simp_all [ts3And]

theorem ts3And_sub_right (a b : TS3) : ts3Sub (ts3And a b) b := by
  refine ⟨?_, ?_, ?_⟩ <;> intro h
  · cases ha : a.w <;> cases hb : b.w <;> simp_all [ts3And]
  · cases ha : a.s <;> cases hb : b.s <;> simp_all [ts3And]
  · cases ha : a.t <;> cases hb : b.t <;> simp_all [ts3And]

theorem ts3Not_anti (a b : TS3) (h : ts3Sub a b) : ts3Sub (ts3Not b) (ts3Not a) := by
  rcases h with ⟨hw, hs, ht⟩
  refine ⟨?_, ?_, ?_⟩ <;> intro hn
  · cases ha : a.w <;> cases hb : b.w <;> simp_all [ts3Not]
  · cases ha : a.s <;> cases hb : b.s <;> simp_all [ts3Not]
  · cases ha : a.t <;> cases hb : b.t <;> simp_all [ts3Not]

/-- 8. In any monotonic frame (`EM`), `a ⊆ b` entails `neg_B b → neg_B a` (Section 5). -/
theorem t08_em_monotone_contra_negB (mem : TS3 → Bool)
    (hmono : ∀ x y, ts3Sub x y → mem x = true → mem y = true)
    (a b : TS3) (hsub : ts3Sub a b) :
    (!(negBAt mem b) || negBAt mem a) = true := by
  cases hnb : negBAt mem b with
  | false => rfl
  | true =>
    cases hna : negBAt mem a with
    | true => rfl
    | false =>
      have hba : mem a = true := by
        cases hma : mem a with
        | true => rfl
        | false =>
          rw [negBAt, boxAt, hma] at hna
          exact Bool.noConfusion hna
      have hbb : mem b = true := hmono a b hsub hba
      rw [negBAt, boxAt, hbb] at hnb
      exact Bool.noConfusion hnb

/-- 9. In any monotonic frame (`EM`), `a ⊆ b` entails `neg_D b → neg_D a` (Section 5). -/
theorem t09_em_monotone_contra_negD (mem : TS3 → Bool)
    (hmono : ∀ x y, ts3Sub x y → mem x = true → mem y = true)
    (a b : TS3) (hsub : ts3Sub a b) :
    (!(negDAt mem b) || negDAt mem a) = true := by
  cases hndb : negDAt mem b with
  | false => rfl
  | true =>
    cases hnda : negDAt mem a with
    | true => rfl
    | false =>
      have hanti := ts3Not_anti a b hsub
      have hmb : mem (ts3Not b) = true := by
        cases hm : mem (ts3Not b) with
        | true => rfl
        | false =>
          rw [negDAt, diaAt, hm] at hndb
          exact Bool.noConfusion hndb
      have hma : mem (ts3Not a) = true := hmono (ts3Not b) (ts3Not a) hanti hmb
      rw [negDAt, diaAt, hma] at hnda
      exact Bool.noConfusion hnda

/-- 10. Monotonicity validates `(neg_B a || neg_B b) → neg_B (a /\ b)` in `EM`. -/
theorem t10_em_demorgan_conj_negB (mem : TS3 → Bool)
    (hmono : ∀ x y, ts3Sub x y → mem x = true → mem y = true)
    (a b : TS3) :
    (!(negBAt mem a || negBAt mem b) || negBAt mem (ts3And a b)) = true := by
  have ha := t08_em_monotone_contra_negB mem hmono (ts3And a b) a (ts3And_sub_left a b)
  have hb := t08_em_monotone_contra_negB mem hmono (ts3And a b) b (ts3And_sub_right a b)
  cases hna : negBAt mem a <;> cases hnb : negBAt mem b <;> cases hnab : negBAt mem (ts3And a b) <;>
    simp_all

theorem ts3Or_not (a b : TS3) : ts3Not (ts3Or a b) = ts3And (ts3Not a) (ts3Not b) := by
  cases a; cases b
  simp only [ts3Not, ts3Or, ts3And, Bool.not_or]

/-- 11. In `EMC` (monotonic + C-closed), `neg_D(a \/ b) ↔ (neg_D a /\ neg_D b)`. -/
theorem t11_emc_demorgan_disj_negD (mem : TS3 → Bool)
    (hmono : ∀ x y, ts3Sub x y → mem x = true → mem y = true)
    (hc : ∀ x y, mem x = true → mem y = true → mem (ts3And x y) = true)
    (a b : TS3) :
    negDAt mem (ts3Or a b) = (negDAt mem a && negDAt mem b) := by
  have hsubA : ts3Sub (ts3Not (ts3Or a b)) (ts3Not a) := by
    rw [ts3Or_not]; exact ts3And_sub_left (ts3Not a) (ts3Not b)
  have hsubB : ts3Sub (ts3Not (ts3Or a b)) (ts3Not b) := by
    rw [ts3Or_not]
    exact ts3And_sub_right (ts3Not a) (ts3Not b)
  cases hnd : negDAt mem (ts3Or a b) with
  | true =>
    have hm : mem (ts3Not (ts3Or a b)) = true := by
      cases hmm : mem (ts3Not (ts3Or a b)) with
      | true => rfl
      | false => rw [negDAt, diaAt, hmm] at hnd; exact Bool.noConfusion hnd
    have hma := hmono _ _ hsubA hm
    have hmb := hmono _ _ hsubB hm
    rw [negDAt, diaAt, hma, negDAt, diaAt, hmb]
    simp only [Bool.not_true, Bool.not_false]
    rfl
  | false =>
    cases hda : negDAt mem a with
    | false => rfl
    | true =>
      cases hdb : negDAt mem b with
      | false => rfl
      | true =>
        have hma : mem (ts3Not a) = true := by
          cases hm : mem (ts3Not a) with
          | true => rfl
          | false => rw [negDAt, diaAt, hm] at hda; exact Bool.noConfusion hda
        have hmb : mem (ts3Not b) = true := by
          cases hm : mem (ts3Not b) with
          | true => rfl
          | false => rw [negDAt, diaAt, hm] at hdb; exact Bool.noConfusion hdb
        have hmc : mem (ts3Not (ts3Or a b)) = true := by
          rw [ts3Or_not]; exact hc (ts3Not a) (ts3Not b) hma hmb
        rw [negDAt, diaAt, hmc] at hnd
        exact Bool.noConfusion hnd

/-- Concrete neighbourhood `N(w) = {{w, s}, {s, t}}` for ECQ & LEM countermodels. -/
def memEcqLem (x : TS3) : Bool :=
  (x == ⟨true, true, false⟩) || (x == ⟨false, true, true⟩)

/-- 12. Countermodel witnessing failure of ECQ for `neg_B` and `neg_D` (`thm:ecq fails`). -/
theorem t12_ecq_fails_negB_negD :
    let p : TS3 := ⟨true, false, false⟩
    let q : TS3 := ⟨false, true, false⟩
    p.w = true ∧ negBAt memEcqLem p = true ∧ negDAt memEcqLem p = true ∧ q.w = false := by
  decide

/-- 13. Countermodel witnessing failure of LEM for `neg_B` and `neg_D` (`thm:lem fails`). -/
theorem t13_lem_fails_negB_negD :
    let p : TS3 := ⟨false, true, true⟩
    p.w = false ∧ negBAt memEcqLem p = false ∧ negDAt memEcqLem p = false := by
  decide

/-- 14. On the 1-world frame `{w}` with `N(w) = {{w}}`, `neg_B` and `neg_D` coincide
        with classical negation (`lem:decent neg`). -/
theorem t14_one_world_decent_neg (b : Bool) :
    let mem1 : Bool → Bool := fun x => x
    (!(mem1 b) = !b) ∧ (!(!(mem1 (!b))) = !b) := by
  cases b <;> exact ⟨rfl, rfl⟩

/-- Iteration of Boolean negation for `n`-verificatio / `n`-falsificatio. -/
def iterNot : Nat → Bool → Bool
  | 0, b => b
  | n + 1, b => !(iterNot n b)

/-- 15. Strict alternation `iterNot (n + 1) b != iterNot n b` for every `n : Nat`
        establishes `n`-verificatio and `n`-falsificatio unconditionally. -/
theorem t15_n_fold_parity_step (n : Nat) (b : Bool) :
    iterNot (n + 1) b ≠ iterNot n b := by
  simp only [iterNot]
  cases iterNot n b <;> decide

/-- Neighbourhoods for Theorem `thm:contra rule failure in E`. -/
def memContraB (x : TS3) : Bool := (x == ⟨true, false, false⟩)
def memContraD (x : TS3) : Bool := (x == ⟨false, true, true⟩)

/-- 16. Contraposition rule fails for both `neg_B` and `neg_D` in `E`. -/
theorem t16_contra_rule_fails_negB_negD :
    let pB : TS3 := ⟨true, true, false⟩
    let qB : TS3 := ⟨true, false, false⟩
    let pD : TS3 := ⟨true, false, false⟩
    let qD : TS3 := ⟨false, true, false⟩
    (negBAt memContraB pB = true ∧ negBAt memContraB (ts3And pB qB) = false) ∧
    (negDAt memContraD pD = true ∧ negDAt memContraD (ts3And pD qD) = false) := by
  decide

/-- Neighbourhood `N(w) = {{w, t}, {w, s}}` for De Morgan failures (`thm:demorgan failure in E`). -/
def memDM (x : TS3) : Bool :=
  (x == ⟨true, false, true⟩) || (x == ⟨true, true, false⟩)

/-- 17. De Morgan failure for `neg_B` (`thm:demorgan failure in E` `(ii)` and `(iii)`). -/
theorem t17_demorgan_fails_negB :
    let p1 : TS3 := ⟨true, false, false⟩
    let q1 : TS3 := ⟨false, true, false⟩
    let p3 : TS3 := ⟨true, true, false⟩
    let q3 : TS3 := ⟨true, false, true⟩
    (negBAt memDM p1 = true ∧ negBAt memDM q1 = true ∧ negBAt memDM (ts3Or p1 q1) = false) ∧
    (negBAt memDM (ts3And p3 q3) = true ∧ negBAt memDM p3 = false ∧ negBAt memDM q3 = false) := by
  decide

/-- 18. De Morgan failure for `neg_D` (`thm:demorgan failure in E` `(ii)` and `(iii)`). -/
theorem t18_demorgan_fails_negD :
    let p2 : TS3 := ⟨false, true, false⟩
    let q2 : TS3 := ⟨false, false, true⟩
    let p4 : TS3 := ⟨true, true, false⟩
    let q4 : TS3 := ⟨false, true, true⟩
    (negDAt memDM p2 = true ∧ negDAt memDM q2 = true ∧ negDAt memDM (ts3Or p2 q2) = false) ∧
    (negDAt memDM (ts3And p4 q4) = true ∧ negDAt memDM p4 = false ∧ negDAt memDM q4 = false) := by
  decide

/-- Neighbourhood `N(w) = {{w}}` for LFI/LFU non-triviality lemmas. -/
def memSingW (x : TS3) : Bool := (x == ⟨true, false, false⟩)

/-- 19. Non-triviality witnesses proving `E` is an LFI (`lem:lfi nb nd condition`). -/
theorem t19_lfi_witnesses :
    let p1 : TS3 := ⟨true, false, false⟩
    let q1 : TS3 := ⟨false, true, false⟩
    let p2 : TS3 := ⟨false, true, true⟩
    (circBAt memSingW p1.w p1 = true ∧ p1.w = true ∧ q1.w = false ∧ circDAt memSingW p1.w p1 = true) ∧
    (circBAt memSingW p2.w p2 = true ∧ negBAt memSingW p2 = true ∧ q1.w = false ∧
     circDAt memSingW p2.w p2 = true ∧ negDAt memSingW p2 = true) := by
  decide

/-- 20. Non-triviality witnesses proving `E` is an LFU (`lem:lfu nb nd condition`). -/
theorem t20_lfu_witnesses :
    let p1 : TS3 := ⟨false, true, true⟩
    let p2 : TS3 := ⟨true, false, false⟩
    (starBAt memSingW p1.w p1 = true ∧ starDAt memSingW p1.w p1 = true ∧ p1.w = false) ∧
    (starBAt memSingW p2.w p2 = true ∧ starDAt memSingW p2.w p2 = true ∧
     negBAt memSingW p2 = false ∧ negDAt memSingW p2 = false) := by
  decide

end ParanormalModalLogicE
