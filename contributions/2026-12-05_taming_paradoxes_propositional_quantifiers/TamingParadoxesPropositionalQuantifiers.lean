/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.29149
(Jie Fan, "Taming Fitch's and Humberstone's Paradoxes").

20 constructive theorems covering:
- Bitmask complement, implication, and modal m_R monotonicity (t01-t03, t20)
- General special-form domain closure invariant: any (~, K)-formula stays in P when
  P is closed under complement and m_K (t04)
- Explicit Humberstone M_1 countermodel: premise (i) valid while (ii), blocked lemma,
  and (ix) fail; intersection-closure breaks (i) (t05-t09)
- Explicit Dual Humberstone M_2 countermodel: (i') valid while (ii'), (ix') fail;
  union-closure breaks (i') (t10-t12)
- Explicit Fitch M_Fitch countermodel: R_K reflexive, P closed under complement & m_K,
  m_Box & cap break P, (i'') true at s, Moore = {s}, (ii'') & (xii'') false at s (t13-t16)
- Prenex splitting over arbitrary predicates (t17), forall-E soundness (t18),
  and exhaustive 64-frame Boolean-closure collapse of Fitch's Paradox (t19)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace TamingParadoxesPropositionalQuantifiers

def allLt : Nat → (Nat → Bool) → Bool
  | 0, _ => true
  | k + 1, f => f k && allLt k f

private theorem allLt_iff (n : Nat) (f : Nat → Bool) :
    And (allLt n f = true → ∀ k : Nat, k < n → f k = true)
        ((∀ k : Nat, k < n → f k = true) → allLt n f = true) := by
  induction n with
  | zero =>
      constructor
      · intro _ k hk; exact absurd hk (Nat.not_lt_zero k)
      · intro _; rfl
  | succ n ih =>
      constructor
      · intro hall k hk
        dsimp [allLt] at hall
        cases hfn : f n with
        | false => rw [hfn] at hall; contradiction
        | true =>
            rw [hfn] at hall
            cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hk) with
            | inl hlt => exact ih.1 hall k hlt
            | inr heq => rw [heq]; exact hfn
      · intro h
        dsimp [allLt]
        rw [h n (Nat.lt_succ_self n)]
        exact ih.2 (fun k hk => h k (Nat.lt_trans hk (Nat.lt_succ_self n)))

def hasBit (m w : Nat) : Bool := (m / 2 ^ w) % 2 == 1

def mkMask3 (b0 b1 b2 : Bool) : Nat :=
  (if b0 then 1 else 0) + (if b1 then 2 else 0) + (if b2 then 4 else 0)

private theorem hasBit_mkMask3_0 (b0 b1 b2 : Bool) : hasBit (mkMask3 b0 b1 b2) 0 = b0 := by
  cases b0 <;> cases b1 <;> cases b2 <;> decide

private theorem hasBit_mkMask3_1 (b0 b1 b2 : Bool) : hasBit (mkMask3 b0 b1 b2) 1 = b1 := by
  cases b0 <;> cases b1 <;> cases b2 <;> decide

private theorem hasBit_mkMask3_2 (b0 b1 b2 : Bool) : hasBit (mkMask3 b0 b1 b2) 2 = b2 := by
  cases b0 <;> cases b1 <;> cases b2 <;> decide

def comp3 (m : Nat) : Nat := 7 - (m % 8)

def cap3 (a b : Nat) : Nat :=
  mkMask3 (hasBit a 0 && hasBit b 0) (hasBit a 1 && hasBit b 1) (hasBit a 2 && hasBit b 2)

def cup3 (a b : Nat) : Nat :=
  mkMask3 (hasBit a 0 || hasBit b 0) (hasBit a 1 || hasBit b 1) (hasBit a 2 || hasBit b 2)

def imp3 (a b : Nat) : Nat := cup3 (comp3 a) b

def mOp3 (rel : Nat → Nat) (x : Nat) : Nat :=
  let s0 := (!hasBit (rel 0) 0 || hasBit x 0) && (!hasBit (rel 0) 1 || hasBit x 1) && (!hasBit (rel 0) 2 || hasBit x 2)
  let s1 := (!hasBit (rel 1) 0 || hasBit x 0) && (!hasBit (rel 1) 1 || hasBit x 1) && (!hasBit (rel 1) 2 || hasBit x 2)
  let s2 := (!hasBit (rel 2) 0 || hasBit x 0) && (!hasBit (rel 2) 1 || hasBit x 1) && (!hasBit (rel 2) 2 || hasBit x 2)
  mkMask3 s0 s1 s2

inductive SpecialForm where
  | var : Nat → SpecialForm
  | neg : SpecialForm → SpecialForm
  | know : SpecialForm → SpecialForm

def evalSpecial (rK : Nat → Nat) (val : Nat → Nat) : SpecialForm → Nat
  | SpecialForm.var i => val i % 8
  | SpecialForm.neg a => comp3 (evalSpecial rK val a)
  | SpecialForm.know a => mOp3 rK (evalSpecial rK val a)

inductive PQForm where
  | var : Nat → PQForm
  | neg : PQForm → PQForm
  | and : PQForm → PQForm → PQForm
  | or : PQForm → PQForm → PQForm
  | imp : PQForm → PQForm → PQForm
  | box : PQForm → PQForm
  | knowA : Nat → PQForm → PQForm
  | allQ : Nat → PQForm → PQForm

def diaPQ (a : PQForm) : PQForm := PQForm.neg (PQForm.box (PQForm.neg a))

def setVal (val : Nat → Nat) (x v : Nat) (y : Nat) : Nat :=
  if y == x then v else val y

def truthSet (rBox : Nat → Nat) (rK : Nat → Nat → Nat) (domP : Nat → Bool)
    (val : Nat → Nat) : PQForm → Nat
  | PQForm.var i => val i
  | PQForm.neg a => comp3 (truthSet rBox rK domP val a)
  | PQForm.and a b => cap3 (truthSet rBox rK domP val a) (truthSet rBox rK domP val b)
  | PQForm.or a b => cup3 (truthSet rBox rK domP val a) (truthSet rBox rK domP val b)
  | PQForm.imp a b => imp3 (truthSet rBox rK domP val a) (truthSet rBox rK domP val b)
  | PQForm.box a => mOp3 rBox (truthSet rBox rK domP val a)
  | PQForm.knowA ag a => mOp3 (rK ag) (truthSet rBox rK domP val a)
  | PQForm.allQ x body =>
      let ok0 := allLt 8 (fun m => !domP m || hasBit (truthSet rBox rK domP (setVal val x m) body) 0)
      let ok1 := allLt 8 (fun m => !domP m || hasBit (truthSet rBox rK domP (setVal val x m) body) 1)
      let ok2 := allLt 8 (fun m => !domP m || hasBit (truthSet rBox rK domP (setVal val x m) body) 2)
      mkMask3 ok0 ok1 ok2

def forces3 (rBox : Nat → Nat) (rK : Nat → Nat → Nat) (domP : Nat → Bool)
    (val : Nat → Nat) (w : Nat) (phi : PQForm) : Bool :=
  hasBit (truthSet rBox rK domP val phi) w

-- 1. Bitmask Algebra & Special-Form Invariance
theorem t01_comp3_involution :
    allLt 8 (fun m => comp3 (comp3 m) == m) = true := by decide

theorem t02_imp3_equiv_disj :
    allLt 8 (fun a => allLt 8 (fun b => allLt 3 (fun w =>
      hasBit (imp3 a b) w == (!hasBit a w || hasBit b w)))) = true := by decide

theorem t03_mOp3_row_monotone (row a b : Nat)
    (hsub : allLt 3 (fun i => !hasBit a i || hasBit b i) = true) :
    allLt 3 (fun i => !hasBit row i || hasBit a i) = true →
    allLt 3 (fun i => !hasBit row i || hasBit b i) = true := by
  intro ha
  apply (allLt_iff 3 _).2
  intro i hi
  have h1 := (allLt_iff 3 _).1 ha i hi
  have h2 := (allLt_iff 3 _).1 hsub i hi
  cases hr : hasBit row i <;> cases hha : hasBit a i <;> cases hhb : hasBit b i
  all_goals (try rfl)
  · rw [hr, hha] at h1; contradiction
  · rw [hha, hhb] at h2; contradiction

theorem t04_special_form_domain_invariant (rK : Nat → Nat) (domP : Nat → Bool) (val : Nat → Nat)
    (hvars : ∀ i : Nat, domP (val i % 8) = true)
    (hcomp : ∀ x : Nat, x < 8 → domP x = true → domP (comp3 x) = true)
    (hmK : ∀ x : Nat, x < 8 → domP x = true → domP (mOp3 rK x) = true) :
    ∀ f : SpecialForm, And (evalSpecial rK val f < 8) (domP (evalSpecial rK val f) = true)
  | SpecialForm.var i => ⟨Nat.mod_lt (val i) (by decide), hvars i⟩
  | SpecialForm.neg a => by
      have iha := t04_special_form_domain_invariant rK domP val hvars hcomp hmK a
      have hx : evalSpecial rK val a < 8 := iha.1
      have hdom : domP (evalSpecial rK val a) = true := iha.2
      dsimp [evalSpecial, comp3]
      have hmod : evalSpecial rK val a % 8 = evalSpecial rK val a := Nat.mod_eq_of_lt hx
      constructor
      · rw [hmod]
        exact Nat.lt_of_le_of_lt (Nat.sub_le 7 (evalSpecial rK val a)) (by decide)
      · exact hcomp (evalSpecial rK val a) hx hdom
  | SpecialForm.know a => by
      have iha := t04_special_form_domain_invariant rK domP val hvars hcomp hmK a
      dsimp [evalSpecial]
      constructor
      · dsimp [mOp3, mkMask3]
        cases ((!hasBit (rK 0) 0 || hasBit (evalSpecial rK val a) 0) &&
               (!hasBit (rK 0) 1 || hasBit (evalSpecial rK val a) 1) &&
               (!hasBit (rK 0) 2 || hasBit (evalSpecial rK val a) 2)) <;>
        cases ((!hasBit (rK 1) 0 || hasBit (evalSpecial rK val a) 0) &&
               (!hasBit (rK 1) 1 || hasBit (evalSpecial rK val a) 1) &&
               (!hasBit (rK 1) 2 || hasBit (evalSpecial rK val a) 2)) <;>
        cases ((!hasBit (rK 2) 0 || hasBit (evalSpecial rK val a) 0) &&
               (!hasBit (rK 2) 1 || hasBit (evalSpecial rK val a) 1) &&
               (!hasBit (rK 2) 2 || hasBit (evalSpecial rK val a) 2)) <;> decide
      · exact hmK (evalSpecial rK val a) iha.1 iha.2

-- 2. Explicit Humberstone M_1 Countermodel (line 180)
def rZero (_ : Nat) : Nat := 0
def rHum (ag w : Nat) : Nat :=
  if w == 0 then (if ag == 0 then 2 else 4) else 0
def domHum1 (m : Nat) : Bool := (m == 3) || (m == 5)
def domHum1Cap (m : Nat) : Bool := (m == 3) || (m == 5) || (m == 1)
def valHum1 (x : Nat) : Nat := if x == 0 then 3 else 5

def humPremise : PQForm :=
  PQForm.allQ 0 (PQForm.imp (PQForm.var 0) (PQForm.or (PQForm.knowA 0 (PQForm.var 0)) (PQForm.knowA 1 (PQForm.var 0))))

def humInst : PQForm :=
  PQForm.imp (PQForm.and (PQForm.var 0) (PQForm.var 1))
             (PQForm.or (PQForm.knowA 0 (PQForm.and (PQForm.var 0) (PQForm.var 1)))
                        (PQForm.knowA 1 (PQForm.and (PQForm.var 0) (PQForm.var 1))))

def humConc : PQForm :=
  PQForm.or (PQForm.allQ 0 (PQForm.imp (PQForm.var 0) (PQForm.knowA 0 (PQForm.var 0))))
            (PQForm.allQ 1 (PQForm.imp (PQForm.var 1) (PQForm.knowA 1 (PQForm.var 1))))

def humBlocked : PQForm :=
  PQForm.imp
    (PQForm.and (PQForm.or (PQForm.knowA 0 (PQForm.var 0)) (PQForm.knowA 1 (PQForm.var 0)))
                (PQForm.or (PQForm.knowA 0 (PQForm.var 1)) (PQForm.knowA 1 (PQForm.var 1))))
    (PQForm.or (PQForm.knowA 0 (PQForm.and (PQForm.var 0) (PQForm.var 1)))
               (PQForm.knowA 1 (PQForm.and (PQForm.var 0) (PQForm.var 1))))

theorem t05_humberstone_M1_premise_holds :
    forces3 rZero rHum domHum1 valHum1 0 humPremise = true := by decide

theorem t06_humberstone_M1_instantiation_fails :
    forces3 rZero rHum domHum1 valHum1 0 humInst = false := by decide

theorem t07_humberstone_M1_blocked_lemma_fails :
    forces3 rZero rHum domHum1 valHum1 0 humBlocked = false := by decide

theorem t08_humberstone_M1_conclusion_fails :
    forces3 rZero rHum domHum1 valHum1 0 humConc = false := by decide

theorem t09_humberstone_cap_closure_breaks_premise :
    And (cap3 3 5 = 1) (forces3 rZero rHum domHum1Cap valHum1 0 humPremise = false) := by
  constructor <;> decide

-- 3. Explicit Dual Humberstone M_2 Countermodel (line 198)
def domHum2 (m : Nat) : Bool := (m == 2) || (m == 4)
def domHum2Cup (m : Nat) : Bool := (m == 2) || (m == 4) || (m == 6)
def valHum2 (x : Nat) : Nat := if x == 0 then 2 else 4

def hum2Premise : PQForm :=
  PQForm.allQ 0 (PQForm.imp (PQForm.and (PQForm.knowA 0 (PQForm.var 0)) (PQForm.knowA 1 (PQForm.var 0))) (PQForm.var 0))

def hum2Inst : PQForm :=
  PQForm.imp (PQForm.and (PQForm.knowA 0 (PQForm.or (PQForm.var 0) (PQForm.var 1)))
                         (PQForm.knowA 1 (PQForm.or (PQForm.var 0) (PQForm.var 1))))
             (PQForm.or (PQForm.var 0) (PQForm.var 1))

def hum2Conc : PQForm :=
  PQForm.or (PQForm.allQ 0 (PQForm.imp (PQForm.knowA 0 (PQForm.var 0)) (PQForm.var 0)))
            (PQForm.allQ 1 (PQForm.imp (PQForm.knowA 1 (PQForm.var 1)) (PQForm.var 1)))

theorem t10_dual_humberstone_M2_premise_holds :
    forces3 rZero rHum domHum2 valHum2 0 hum2Premise = true := by decide

theorem t11_dual_humberstone_M2_inst_and_conc_fail :
    And (forces3 rZero rHum domHum2 valHum2 0 hum2Inst = false)
        (forces3 rZero rHum domHum2 valHum2 0 hum2Conc = false) := by
  constructor <;> decide

theorem t12_dual_humberstone_cup_closure_breaks_premise :
    And (cup3 2 4 = 6) (forces3 rZero rHum domHum2Cup valHum2 0 hum2Premise = false) := by
  constructor <;> decide

-- 4. Explicit Fitch Countermodel M_Fitch (line 265)
def rBoxFitch (w : Nat) : Nat := if w == 0 then 6 else 0
def rKFitch (_ w : Nat) : Nat :=
  match w with
  | 0 => 7
  | 1 => 2
  | 2 => 4
  | _ => 0
def domFitch (m : Nat) : Bool := (m == 3) || (m == 4) || (m == 2) || (m == 5)
def valFitch (_ : Nat) : Nat := 3

def fitchPremise : PQForm :=
  PQForm.allQ 0 (PQForm.imp (PQForm.var 0) (diaPQ (PQForm.knowA 0 (PQForm.var 0))))

def mooreForm : PQForm :=
  PQForm.and (PQForm.var 0) (PQForm.neg (PQForm.knowA 0 (PQForm.var 0)))

def fitchInst : PQForm :=
  PQForm.imp mooreForm (diaPQ (PQForm.knowA 0 mooreForm))

def fitchOmniscience : PQForm :=
  PQForm.allQ 0 (PQForm.imp (PQForm.var 0) (PQForm.knowA 0 (PQForm.var 0)))

theorem t13_fitch_rk_reflexive_and_domain_closed :
    And (allLt 3 (fun w => hasBit (rKFitch 0 w) w) = true)
        (allLt 8 (fun m => !domFitch m || (domFitch (comp3 m) && domFitch (mOp3 (rKFitch 0) m))) = true) := by
  constructor <;> decide

theorem t14_fitch_mBox_and_cap_escape_domain :
    And (And (mOp3 rBoxFitch 3 = 6) (domFitch 6 = false))
        (And (cap3 3 5 = 1) (domFitch 1 = false)) := by
  constructor <;> constructor <;> decide

theorem t15_fitch_premise_holds_at_s :
    forces3 rBoxFitch rKFitch domFitch valFitch 0 fitchPremise = true := by decide

theorem t16_fitch_inst_omniscience_fail_at_s :
    And (truthSet rBoxFitch rKFitch domFitch valFitch mooreForm = 1)
        (And (forces3 rBoxFitch rKFitch domFitch valFitch 0 fitchInst = false)
             (forces3 rBoxFitch rKFitch domFitch valFitch 0 fitchOmniscience = false)) := by
  constructor
  · decide
  · constructor <;> decide

-- 5. Prenex Normalization, Rule Soundness, and Boolean Collapse
theorem t17_prenex_independent_predicates (domP a b : Nat → Bool) :
    allLt 8 (fun m => !domP m || allLt 8 (fun k => !domP k || (a m || b k))) =
    (allLt 8 (fun m => !domP m || a m) || allLt 8 (fun k => !domP k || b k)) := by
  cases ha : allLt 8 (fun m => !domP m || a m) with
  | true =>
      have h1 : allLt 8 (fun m => !domP m || allLt 8 (fun k => !domP k || (a m || b k))) = true := by
        apply (allLt_iff 8 _).2
        intro m hm
        have hm1 := (allLt_iff 8 _).1 ha m hm
        cases hdm : domP m with
        | false => rfl
        | true =>
            rw [hdm] at hm1
            have ham : a m = true := hm1
            have hin : allLt 8 (fun k => !domP k || (a m || b k)) = true := by
              apply (allLt_iff 8 _).2
              intro k _
              rw [ham]
              cases domP k <;> rfl
            rw [hin]; rfl
      rw [h1]; rfl
  | false =>
      cases hb : allLt 8 (fun k => !domP k || b k) with
      | true =>
          have h1 : allLt 8 (fun m => !domP m || allLt 8 (fun k => !domP k || (a m || b k))) = true := by
            apply (allLt_iff 8 _).2
            intro m _
            cases domP m with
            | false => rfl
            | true =>
                have hin : allLt 8 (fun k => !domP k || (a m || b k)) = true := by
                  apply (allLt_iff 8 _).2
                  intro k hk
                  have hk1 := (allLt_iff 8 _).1 hb k hk
                  cases hdk : domP k with
                  | false => rfl
                  | true =>
                      cases hbk : b k with
                      | true => cases a m <;> rfl
                      | false => rw [hdk, hbk] at hk1; contradiction
                rw [hin]; rfl
          rw [h1]; rfl
      | false =>
          cases hlhs : allLt 8 (fun m => !domP m || allLt 8 (fun k => !domP k || (a m || b k))) with
          | false => rfl
          | true =>
              exfalso
              have hne : ¬ allLt 8 (fun m => !domP m || a m) = true := by
                rw [ha]; intro h; contradiction
              apply hne
              apply (allLt_iff 8 _).2
              intro m hm
              cases hdm : domP m with
              | false => rfl
              | true =>
                  cases ham : a m with
                  | true => rfl
                  | false =>
                      exfalso
                      have hne2 : ¬ allLt 8 (fun k => !domP k || b k) = true := by
                        rw [hb]; intro h; contradiction
                      apply hne2
                      apply (allLt_iff 8 _).2
                      intro k hk
                      have hm1 := (allLt_iff 8 _).1 hlhs m hm
                      rw [hdm] at hm1
                      have hk1 := (allLt_iff 8 _).1 hm1 k hk
                      rw [ham] at hk1
                      cases hdk : domP k <;> cases hbk : b k
                      all_goals (try rfl)
                      rw [hdk, hbk] at hk1; contradiction

theorem t18_forall_elim_var_sound (rBox : Nat → Nat) (rK : Nat → Nat → Nat)
    (domP : Nat → Bool) (val : Nat → Nat) (p q : Nat) (body : PQForm)
    (hqlt : val q < 8) (hqdom : domP (val q) = true) :
    forces3 rBox rK domP val 0 (PQForm.allQ p body) = true →
    forces3 rBox rK domP (setVal val p (val q)) 0 body = true := by
  intro hall
  dsimp [forces3, truthSet] at hall
  rw [hasBit_mkMask3_0] at hall
  have hq := (allLt_iff 8 _).1 hall (val q) hqlt
  rw [hqdom] at hq
  exact hq

-- Exhaustive 64-frame Boolean collapse of Fitch's Paradox: over full P({0,1,2}) with reflexive R_K,
-- forall p(p -> Dia K p) implies forall p(p -> K p)!
def domAll (_ : Nat) : Bool := true

def rKFromBits (bits : Nat) (w : Nat) : Nat :=
  match w with
  | 0 => 1 + (if (bits % 2 == 1) then 2 else 0) + (if ((bits / 2) % 2 == 1) then 4 else 0)
  | 1 => 2 + (if ((bits / 4) % 2 == 1) then 1 else 0) + (if ((bits / 8) % 2 == 1) then 4 else 0)
  | 2 => 4 + (if ((bits / 16) % 2 == 1) then 1 else 0) + (if ((bits / 32) % 2 == 1) then 2 else 0)
  | _ => 0

theorem t19_fitch_boolean_collapse_exhaustive_rK_refl :
    allLt 64 (fun bits =>
      !(forces3 rBoxFitch (fun _ => rKFromBits bits) domAll valFitch 0 fitchPremise) ||
      forces3 rBoxFitch (fun _ => rKFromBits bits) domAll valFitch 0 fitchOmniscience) = true := by
  decide

private theorem mOp3_bit_monotone (row a b : Nat)
    (hsub : allLt 3 (fun i => !hasBit a i || hasBit b i) = true) :
    !((!hasBit row 0 || hasBit a 0) && (!hasBit row 1 || hasBit a 1) && (!hasBit row 2 || hasBit a 2)) ||
      ((!hasBit row 0 || hasBit b 0) && (!hasBit row 1 || hasBit b 1) && (!hasBit row 2 || hasBit b 2)) = true := by
  have b0 := (allLt_iff 3 _).1 hsub 0 (by decide)
  have b1 := (allLt_iff 3 _).1 hsub 1 (by decide)
  have b2 := (allLt_iff 3 _).1 hsub 2 (by decide)
  cases r0 : hasBit row 0 <;> cases r1 : hasBit row 1 <;> cases r2 : hasBit row 2 <;>
  cases ha0 : hasBit a 0 <;> cases ha1 : hasBit a 1 <;> cases ha2 : hasBit a 2 <;>
  cases hb0 : hasBit b 0 <;> cases hb1 : hasBit b 1 <;> cases hb2 : hasBit b 2
  all_goals (try rfl)
  all_goals (try (rw [ha0, hb0] at b0; contradiction))
  all_goals (try (rw [ha1, hb1] at b1; contradiction))
  all_goals (try (rw [ha2, hb2] at b2; contradiction))

theorem t20_rule_mono_sound (rel : Nat → Nat) (a b : Nat)
    (hsub : allLt 3 (fun i => !hasBit a i || hasBit b i) = true) :
    allLt 3 (fun w => !hasBit (mOp3 rel a) w || hasBit (mOp3 rel b) w) = true := by
  apply (allLt_iff 3 _).2
  intro w hw
  have h0 : w = 0 ∨ w = 1 ∨ w = 2 := by
    cases w with
    | zero => exact Or.inl rfl
    | succ w1 =>
        cases w1 with
        | zero => exact Or.inr (Or.inl rfl)
        | succ w2 =>
            cases w2 with
            | zero => exact Or.inr (Or.inr rfl)
            | succ w3 => exact absurd hw (Nat.not_lt_of_le (Nat.le_add_left 3 w3))
  rcases h0 with rfl | rfl | rfl
  · dsimp [mOp3]
    rw [hasBit_mkMask3_0, hasBit_mkMask3_0]
    exact mOp3_bit_monotone (rel 0) a b hsub
  · dsimp [mOp3]
    rw [hasBit_mkMask3_1, hasBit_mkMask3_1]
    exact mOp3_bit_monotone (rel 1) a b hsub
  · dsimp [mOp3]
    rw [hasBit_mkMask3_2, hasBit_mkMask3_2]
    exact mOp3_bit_monotone (rel 2) a b hsub

end TamingParadoxesPropositionalQuantifiers
