/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.29182
(Jie Fan, "A logic of strong contingency").

20 constructive theorems covering:
- Constructive multimodal semantics for Box, Delta, WeakBox (boxdot), WeakDelta (trianglecdot)
- Core general semantic validities: wbox<-box, Delta->trianglecdot, trianglecdot<->(boxdot v boxdot~),
  almost-definability (Prop 3), Fact 15 (<2 distinct successors), and all 3 K^{trianglecdot} axioms
  (Con, Dis, Equiv) over arbitrary finite frames (t01-t06, t13-t15)
- Irreflexive reduction invariance & W x {+,-} strict irreflexivity (t07, t19-t20)
- Explicit S5 expressivity separations & undefinability models (t08-t12)
- Non-transfer countermodels M1 (refl), M2 (transitivity-repaired), M3 (Euclidean) (t16-t18)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace StrongContingencyModalLogic

inductive MForm where
  | var : Nat → MForm
  | neg : MForm → MForm
  | and : MForm → MForm → MForm
  | or : MForm → MForm → MForm
  | imp : MForm → MForm → MForm
  | box : MForm → MForm
  | delta : MForm → MForm
  | wbox : MForm → MForm
  | wdelta : MForm → MForm

def allLt : Nat → (Nat → Bool) → Bool
  | 0, _ => true
  | k + 1, f => f k && allLt k f

private theorem allLt_iff (n : Nat) (f : Nat → Bool) :
    And (allLt n f = true → ∀ k : Nat, k < n → f k = true)
        ((∀ k : Nat, k < n → f k = true) → allLt n f = true) := by
  induction n with
  | zero =>
      constructor
      · intro _ k hk
        exact absurd hk (Nat.not_lt_zero k)
      · intro _
        rfl
  | succ n ih =>
      constructor
      · intro hall k hk
        dsimp [allLt] at hall
        cases hfn : f n with
        | false =>
            rw [hfn] at hall
            contradiction
        | true =>
            rw [hfn] at hall
            cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hk) with
            | inl hlt => exact ih.1 hall k hlt
            | inr heq => rw [heq]; exact hfn
      · intro h
        dsimp [allLt]
        rw [h n (Nat.lt_succ_self n)]
        exact ih.2 (fun k hk => h k (Nat.lt_trans hk (Nat.lt_succ_self n)))

def eval (n : Nat) (rel : Nat → Nat → Bool) (val : Nat → Nat → Bool) (w : Nat) : MForm → Bool
  | MForm.var x => val x w
  | MForm.neg a => !(eval n rel val w a)
  | MForm.and a b => eval n rel val w a && eval n rel val w b
  | MForm.or a b => eval n rel val w a || eval n rel val w b
  | MForm.imp a b => !(eval n rel val w a) || eval n rel val w b
  | MForm.box a => allLt n (fun u => !(rel w u) || eval n rel val u a)
  | MForm.delta a =>
      allLt n (fun u => !(rel w u) || eval n rel val u a) ||
      allLt n (fun u => !(rel w u) || !(eval n rel val u a))
  | MForm.wbox a => allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u a)
  | MForm.wdelta a =>
      allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u a) ||
      allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u a))

-- 1. Core Semantic Relationships & Almost-Definability
theorem t01_box_implies_wbox (n w : Nat) (rel : Nat → Nat → Bool) (val : Nat → Nat → Bool) (a : MForm) :
    eval n rel val w (MForm.imp (MForm.box a) (MForm.wbox a)) = true := by
  dsimp [eval]
  cases hbox : allLt n (fun u => !(rel w u) || eval n rel val u a) with
  | false => rfl
  | true =>
      have hw : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u a) = true := by
        apply (allLt_iff n _).2
        intro u hu
        have hu0 := (allLt_iff n _).1 hbox u hu
        cases hru : rel w u <;> cases hwu : (w == u) <;> cases ha : eval n rel val u a
        all_goals (try rfl)
        all_goals (rw [hru, ha] at hu0; contradiction)
      rw [hw]
      rfl

theorem t02_delta_implies_wdelta (n w : Nat) (rel : Nat → Nat → Bool) (val : Nat → Nat → Bool) (a : MForm) :
    eval n rel val w (MForm.imp (MForm.delta a) (MForm.wdelta a)) = true := by
  dsimp [eval]
  cases hd : allLt n (fun u => !(rel w u) || eval n rel val u a) with
  | true =>
      have hw : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u a) = true := by
        apply (allLt_iff n _).2
        intro u hu
        have hu0 := (allLt_iff n _).1 hd u hu
        cases hru : rel w u <;> cases (w == u) <;> cases ha : eval n rel val u a
        all_goals (try rfl)
        all_goals (rw [hru, ha] at hu0; contradiction)
      rw [hw]
      rfl
  | false =>
      cases hdn : allLt n (fun u => !(rel w u) || !(eval n rel val u a)) with
      | false => rfl
      | true =>
          have hwn : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u a)) = true := by
            apply (allLt_iff n _).2
            intro u hu
            have hu0 := (allLt_iff n _).1 hdn u hu
            cases hru : rel w u <;> cases (w == u) <;> cases ha : eval n rel val u a
            all_goals (try rfl)
            all_goals (rw [hru, ha] at hu0; contradiction)
          rw [hwn]
          cases allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u a) <;> rfl

theorem t03_wdelta_equiv_wbox_disj (n w : Nat) (rel : Nat → Nat → Bool) (val : Nat → Nat → Bool) (a : MForm) :
    eval n rel val w (MForm.wdelta a) =
    eval n rel val w (MForm.or (MForm.wbox a) (MForm.wbox (MForm.neg a))) := rfl

theorem t04_almost_definability (n w : Nat) (rel : Nat → Nat → Bool) (val : Nat → Nat → Bool)
    (psi phi : MForm) :
    eval n rel val w (MForm.neg (MForm.wdelta psi)) = true →
    eval n rel val w (MForm.wbox phi) =
    (eval n rel val w (MForm.wdelta phi) && eval n rel val w (MForm.wdelta (MForm.imp psi phi))) := by
  intro hnot
  dsimp [eval] at hnot
  have h1 : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u psi) = false := by
    cases h : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u psi) <;>
      cases h' : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u psi)) <;>
      first | rfl | (rw [h, h'] at hnot; contradiction)
  have h2 : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u psi)) = false := by
    cases h : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u psi)) <;>
      cases h' : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u psi) <;>
      first | rfl | (rw [h, h'] at hnot; contradiction)
  cases hbox : eval n rel val w (MForm.wbox phi) with
  | true =>
      dsimp [eval] at hbox
      have hwd : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) = true := hbox
      have hwimp : allLt n (fun u => !(rel w u) || (w == u) || (!(eval n rel val u psi) || eval n rel val u phi)) = true := by
        apply (allLt_iff n _).2
        intro u hu
        have hu0 := (allLt_iff n _).1 hwd u hu
        cases hru : rel w u <;> cases hwu : (w == u) <;> cases eval n rel val u psi <;> cases hph : eval n rel val u phi
        all_goals (try rfl)
        all_goals (rw [hru, hwu, hph] at hu0; contradiction)
      dsimp [eval]
      rw [hwd, hwimp]
      rfl
  | false =>
      dsimp [eval]
      cases hc1 : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) with
      | true =>
          dsimp [eval] at hbox
          rw [hc1] at hbox
          contradiction
      | false =>
          cases hc2 : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u phi)) with
          | false => rfl
          | true =>
              cases hc3 : allLt n (fun u => !(rel w u) || (w == u) || (!(eval n rel val u psi) || eval n rel val u phi)) with
              | true =>
                  -- Exists v with w R v, v != w, psi(v) = true (since h2 = false) -> from hc2, phi(v) = false;
                  -- hence !(psi v) || phi v = false, contradicting hc3!
                  exfalso
                  have hex : ¬ allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u psi)) = true := by
                    rw [h2]; intro h; contradiction
                  have hsub : ∀ u, u < n → (!(rel w u) || (w == u) || !(eval n rel val u psi)) = true := by
                    intro u hu
                    have hu2 := (allLt_iff n _).1 hc2 u hu
                    have hu3 := (allLt_iff n _).1 hc3 u hu
                    cases hru : rel w u <;> cases hwu : (w == u) <;> cases hps : eval n rel val u psi <;> cases hph : eval n rel val u phi
                    all_goals (try rfl)
                    · rw [hru, hwu, hps, hph] at hu3; contradiction
                    · rw [hru, hwu, hph] at hu2; contradiction
                  exact hex ((allLt_iff n _).2 hsub)
              | false =>
                  cases hc4 : allLt n (fun u => !(rel w u) || (w == u) || !(!(eval n rel val u psi) || eval n rel val u phi)) with
                  | false => rfl
                  | true =>
                      -- If all other worlds have !(psi->phi) = true, then all have psi = true, contradicting h1 = false!
                      exfalso
                      have hex : ¬ allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u psi) = true := by
                        rw [h1]; intro h; contradiction
                      have hsub : ∀ u, u < n → (!(rel w u) || (w == u) || eval n rel val u psi) = true := by
                        intro u hu
                        have hu4 := (allLt_iff n _).1 hc4 u hu
                        cases hru : rel w u <;> cases hwu : (w == u) <;> cases hps : eval n rel val u psi
                        all_goals (try rfl)
                        all_goals (rw [hru, hwu, hps] at hu4; contradiction)
                      exact hex ((allLt_iff n _).2 hsub)

-- 2. K^{trianglecdot} Axioms & Fact 15
theorem t05_axiom_wdelta_con (n w : Nat) (rel : Nat → Nat → Bool) (val : Nat → Nat → Bool)
    (chi phi : MForm) :
    eval n rel val w (MForm.imp (MForm.and (MForm.wdelta (MForm.imp chi phi))
                                          (MForm.wdelta (MForm.imp (MForm.neg chi) phi)))
                                (MForm.wdelta phi)) = true := by
  dsimp [eval]
  cases ha2 : allLt n (fun u => !(rel w u) || (w == u) || !(!(eval n rel val u chi) || eval n rel val u phi)) with
  | true =>
      have hnall : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u phi)) = true := by
        apply (allLt_iff n _).2
        intro u hu
        have h1 := (allLt_iff n _).1 ha2 u hu
        cases hru : rel w u <;> cases hwu : (w == u) <;> cases hc : eval n rel val u chi <;> cases hp : eval n rel val u phi
        all_goals (try rfl)
        all_goals (rw [hru, hwu, hc, hp] at h1; contradiction)
      rw [hnall]
      cases allLt n (fun u => !(rel w u) || (w == u) || (!(eval n rel val u chi) || eval n rel val u phi)) <;>
      cases allLt n (fun u => !(rel w u) || (w == u) || (!(!(eval n rel val u chi)) || eval n rel val u phi)) <;>
      cases allLt n (fun u => !(rel w u) || (w == u) || !(!(!(eval n rel val u chi)) || eval n rel val u phi)) <;>
      cases allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) <;> rfl
  | false =>
      cases hb2 : allLt n (fun u => !(rel w u) || (w == u) || !(!(!(eval n rel val u chi)) || eval n rel val u phi)) with
      | true =>
          have hnall : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u phi)) = true := by
            apply (allLt_iff n _).2
            intro u hu
            have h2 := (allLt_iff n _).1 hb2 u hu
            cases hru : rel w u <;> cases hwu : (w == u) <;> cases hc : eval n rel val u chi <;> cases hp : eval n rel val u phi
            all_goals (try rfl)
            all_goals (rw [hru, hwu, hc, hp] at h2; contradiction)
          rw [hnall]
          cases allLt n (fun u => !(rel w u) || (w == u) || (!(eval n rel val u chi) || eval n rel val u phi)) <;>
          cases allLt n (fun u => !(rel w u) || (w == u) || (!(!(eval n rel val u chi)) || eval n rel val u phi)) <;>
          cases allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) <;> rfl
      | false =>
          cases ha1 : allLt n (fun u => !(rel w u) || (w == u) || (!(eval n rel val u chi) || eval n rel val u phi)) with
          | false => rfl
          | true =>
              cases hb1 : allLt n (fun u => !(rel w u) || (w == u) || (!(!(eval n rel val u chi)) || eval n rel val u phi)) with
              | false => rfl
              | true =>
                  have hall : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) = true := by
                    apply (allLt_iff n _).2
                    intro u hu
                    have h1 := (allLt_iff n _).1 ha1 u hu
                    have h2 := (allLt_iff n _).1 hb1 u hu
                    cases hru : rel w u <;> cases hwu : (w == u) <;> cases hc : eval n rel val u chi <;> cases hp : eval n rel val u phi
                    all_goals (first | rfl | (rw [hru, hwu, hc, hp] at h1; contradiction) | (rw [hru, hwu, hc, hp] at h2; contradiction))
                  rw [hall]; rfl

theorem t06_axiom_wdelta_equiv_neg (n w : Nat) (rel : Nat → Nat → Bool) (val : Nat → Nat → Bool)
    (phi : MForm) :
    eval n rel val w (MForm.wdelta phi) = eval n rel val w (MForm.wdelta (MForm.neg phi)) := by
  dsimp [eval]
  cases h1 : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) <;>
  cases h2 : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u phi))
  · have h3 : allLt n (fun u => !(rel w u) || (w == u) || !(!(eval n rel val u phi))) = false := by
      cases hh : allLt n (fun u => !(rel w u) || (w == u) || !(!(eval n rel val u phi))) with
      | false => rfl
      | true =>
          exfalso
          have hx : ¬ allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) = true := by
            rw [h1]; intro h; contradiction
          apply hx
          apply (allLt_iff n _).2
          intro u hu
          have hy := (allLt_iff n _).1 hh u hu
          cases hru : rel w u <;> cases hwu : (w == u) <;> cases hp : eval n rel val u phi
          all_goals (try rfl)
          all_goals (try (rw [hru, hwu, hp] at hy; contradiction))
    rw [h3]
    try rfl
  · have h3 : allLt n (fun u => !(rel w u) || (w == u) || !(!(eval n rel val u phi))) = false := by
      cases hh : allLt n (fun u => !(rel w u) || (w == u) || !(!(eval n rel val u phi))) with
      | false => rfl
      | true =>
          exfalso
          have hx : ¬ allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) = true := by
            rw [h1]; intro h; contradiction
          apply hx
          apply (allLt_iff n _).2
          intro u hu
          have hy := (allLt_iff n _).1 hh u hu
          cases hru : rel w u <;> cases hwu : (w == u) <;> cases hp : eval n rel val u phi
          all_goals (try rfl)
          all_goals (try (rw [hru, hwu, hp] at hy; contradiction))
    rw [h3]
    try rfl
  · have h3 : allLt n (fun u => !(rel w u) || (w == u) || !(!(eval n rel val u phi))) = true := by
      apply (allLt_iff n _).2
      intro u hu
      have hy := (allLt_iff n _).1 h1 u hu
      cases hru : rel w u <;> cases hwu : (w == u) <;> cases hp : eval n rel val u phi
      all_goals (try rfl)
      all_goals (rw [hru, hwu, hp] at hy; contradiction)
    rw [h3]; rfl
  · rfl

-- 3. Irreflexive Reduction & Fact 15
def irreflRel (rel : Nat → Nat → Bool) (w u : Nat) : Bool :=
  rel w u && !(w == u)

inductive WForm where
  | var : Nat → WForm
  | neg : WForm → WForm
  | and : WForm → WForm → WForm
  | wdelta : WForm → WForm

def toMForm : WForm → MForm
  | WForm.var x => MForm.var x
  | WForm.neg a => MForm.neg (toMForm a)
  | WForm.and a b => MForm.and (toMForm a) (toMForm b)
  | WForm.wdelta a => MForm.wdelta (toMForm a)

def toDeltaMForm : WForm → MForm
  | WForm.var x => MForm.var x
  | WForm.neg a => MForm.neg (toDeltaMForm a)
  | WForm.and a b => MForm.and (toDeltaMForm a) (toDeltaMForm b)
  | WForm.wdelta a => MForm.delta (toDeltaMForm a)

theorem t07_irreflexive_reduction_bridge (n : Nat) (rel : Nat → Nat → Bool)
    (val : Nat → Nat → Bool) (f : WForm) :
    ∀ w : Nat, eval n rel val w (toMForm f) = eval n (irreflRel rel) val w (toDeltaMForm f) := by
  induction f with
  | var _ => intro _; rfl
  | neg a iha =>
      intro w
      dsimp [toMForm, toDeltaMForm, eval]
      rw [iha w]
  | and a b iha ihb =>
      intro w
      dsimp [toMForm, toDeltaMForm, eval]
      rw [iha w, ihb w]
  | wdelta a iha =>
      intro w
      dsimp [toMForm, toDeltaMForm, eval, irreflRel]
      have heq1 : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u (toMForm a)) =
                  allLt n (fun u => !(rel w u && !(w == u)) || eval n (irreflRel rel) val u (toDeltaMForm a)) := by
        cases hc : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u (toMForm a)) with
        | true =>
            symm
            apply (allLt_iff n _).2
            intro u hu
            have hx := (allLt_iff n _).1 hc u hu
            rw [← iha u]
            cases hru : rel w u <;> cases hwu : (w == u) <;> cases ha : eval n rel val u (toMForm a)
            all_goals (try rfl)
            all_goals (rw [hru, hwu, ha] at hx; contradiction)
        | false =>
            symm
            cases hd : allLt n (fun u => !(rel w u && !(w == u)) || eval n (irreflRel rel) val u (toDeltaMForm a)) with
            | false => rfl
            | true =>
                exfalso
                have hx : ¬ allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u (toMForm a)) = true := by
                  rw [hc]; intro h; contradiction
                apply hx
                apply (allLt_iff n _).2
                intro u hu
                have hy := (allLt_iff n _).1 hd u hu
                rw [← iha u] at hy
                cases hru : rel w u <;> cases hwu : (w == u) <;> cases ha : eval n rel val u (toMForm a)
                all_goals (try rfl)
                all_goals (rw [hru, hwu, ha] at hy; contradiction)
      have heq2 : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u (toMForm a))) =
                  allLt n (fun u => !(rel w u && !(w == u)) || !(eval n (irreflRel rel) val u (toDeltaMForm a))) := by
        cases hc : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u (toMForm a))) with
        | true =>
            symm
            apply (allLt_iff n _).2
            intro u hu
            have hx := (allLt_iff n _).1 hc u hu
            rw [← iha u]
            cases hru : rel w u <;> cases hwu : (w == u) <;> cases ha : eval n rel val u (toMForm a)
            all_goals (try rfl)
            all_goals (rw [hru, hwu, ha] at hx; contradiction)
        | false =>
            symm
            cases hd : allLt n (fun u => !(rel w u && !(w == u)) || !(eval n (irreflRel rel) val u (toDeltaMForm a))) with
            | false => rfl
            | true =>
                exfalso
                have hx : ¬ allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u (toMForm a))) = true := by
                  rw [hc]; intro h; contradiction
                apply hx
                apply (allLt_iff n _).2
                intro u hu
                have hy := (allLt_iff n _).1 hd u hu
                rw [← iha u] at hy
                cases hru : rel w u <;> cases hwu : (w == u) <;> cases ha : eval n rel val u (toMForm a)
                all_goals (try rfl)
                all_goals (rw [hru, hwu, ha] at hy; contradiction)
      rw [heq1, heq2]

theorem t08_fact15_unique_other_succ_valid (n w : Nat) (rel : Nat → Nat → Bool)
    (val : Nat → Nat → Bool) (a : MForm)
    (hatmost1 : ∀ u v : Nat, u < n → v < n →
      rel w u = true → (w == u) = false →
      rel w v = true → (w == v) = false → u = v) :
    eval n rel val w (MForm.wdelta a) = true := by
  dsimp [eval]
  cases hc : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u a) with
  | true => rfl
  | false =>
      have halln : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u a)) = true := by
        apply (allLt_iff n _).2
        intro u hu
        cases hru : rel w u with
        | false => rfl
        | true =>
            cases hwu : (w == u) with
            | true => rfl
            | false =>
                cases ha : eval n rel val u a with
                | false => rfl
                | true =>
                    exfalso
                    have hx : ¬ allLt n (fun v => !(rel w v) || (w == v) || eval n rel val v a) = true := by
                      rw [hc]; intro h; contradiction
                    apply hx
                    apply (allLt_iff n _).2
                    intro v hv
                    cases hrv : rel w v with
                    | false => rfl
                    | true =>
                        cases hwv : (w == v) with
                        | true => rfl
                        | false =>
                            have hequv : u = v := hatmost1 u v hu hv hru hwu hrv hwv
                            rw [← hequv, ha]
                            rfl
      rw [halln]; rfl

-- 4. Explicit S5 Expressivity Separations & Frame Undefinability Countermodels
def rel2U (_ _ : Nat) : Bool := true
def rel3U (_ _ : Nat) : Bool := true
def valSame2 (_ _ : Nat) : Bool := true
def valDiff2 (_ w : Nat) : Bool := w == 0
def valThree (_ w : Nat) : Bool := w != 2

theorem t09_s5_delta_separates_wdelta_equiv_models :
    And (eval 2 rel2U valSame2 0 (MForm.delta (MForm.var 0)) = true)
        (eval 2 rel2U valDiff2 0 (MForm.delta (MForm.var 0)) = false) := by
  constructor <;> decide

theorem t10_s5_box_separates_wdelta_equiv_models :
    And (eval 2 rel2U valSame2 0 (MForm.box (MForm.var 0)) = true)
        (eval 2 rel2U valDiff2 0 (MForm.box (MForm.var 0)) = false) := by
  constructor <;> decide

theorem t11_s5_wbox_separates_wdelta_equiv_models :
    And (eval 2 rel2U valSame2 0 (MForm.wbox (MForm.var 0)) = true)
        (eval 2 rel2U valDiff2 0 (MForm.wbox (MForm.var 0)) = false) := by
  constructor <;> decide

theorem t12_s5_wdelta_separates_box_delta_bisim :
    And (eval 3 rel3U valThree 0 (MForm.wdelta (MForm.var 0)) = false)
        (eval 2 rel2U valDiff2 0 (MForm.wdelta (MForm.var 0)) = true) := by
  constructor <;> decide

def relChain3F (w u : Nat) : Bool :=
  (w == 0 && u == 1) || (w == 1 && u == 2)

def relLoop1Fp (_ _ : Nat) : Bool := true

theorem t13_undefinability_F_and_Fp_validate_wdelta :
    And (allLt 8 (fun m =>
          eval 3 relChain3F (fun _ w => ((m / (2 ^ w)) % 2 == 1)) 0 (MForm.wdelta (MForm.var 0)) &&
          eval 3 relChain3F (fun _ w => ((m / (2 ^ w)) % 2 == 1)) 1 (MForm.wdelta (MForm.var 0)) &&
          eval 3 relChain3F (fun _ w => ((m / (2 ^ w)) % 2 == 1)) 2 (MForm.wdelta (MForm.var 0))) = true)
        (allLt 2 (fun m =>
          eval 1 relLoop1Fp (fun _ _ => (m == 1)) 0 (MForm.wdelta (MForm.var 0))) = true) := by
  constructor <;> decide

-- 5. K^{trianglecdot} Third Axiom & Non-Transfer Countermodels M_1, M_2 (Transitive-Repaired), M_3
theorem t14_axiom_wdelta_dis (n w : Nat) (rel : Nat → Nat → Bool) (val : Nat → Nat → Bool)
    (phi psi chi : MForm) :
    eval n rel val w (MForm.imp (MForm.wdelta phi)
                                (MForm.or (MForm.wdelta (MForm.imp phi psi))
                                          (MForm.wdelta (MForm.imp (MForm.neg phi) chi)))) = true := by
  dsimp [eval]
  cases ha1 : allLt n (fun u => !(rel w u) || (w == u) || eval n rel val u phi) with
  | true =>
      have hw : allLt n (fun u => !(rel w u) || (w == u) || (!(!(eval n rel val u phi)) || eval n rel val u chi)) = true := by
        apply (allLt_iff n _).2
        intro u hu
        have hu1 := (allLt_iff n _).1 ha1 u hu
        cases hru : rel w u <;> cases hwu : (w == u) <;> cases hp : eval n rel val u phi
        all_goals (try rfl)
        all_goals (rw [hru, hwu, hp] at hu1; contradiction)
      rw [hw]
      cases allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u phi)) <;>
      cases allLt n (fun u => !(rel w u) || (w == u) || (!(eval n rel val u phi) || eval n rel val u psi)) <;>
      cases allLt n (fun u => !(rel w u) || (w == u) || !(!(eval n rel val u phi) || eval n rel val u psi)) <;> rfl
  | false =>
      cases ha2 : allLt n (fun u => !(rel w u) || (w == u) || !(eval n rel val u phi)) with
      | false => rfl
      | true =>
          have hw : allLt n (fun u => !(rel w u) || (w == u) || (!(eval n rel val u phi) || eval n rel val u psi)) = true := by
            apply (allLt_iff n _).2
            intro u hu
            have hu2 := (allLt_iff n _).1 ha2 u hu
            cases hru : rel w u <;> cases hwu : (w == u) <;> cases hp : eval n rel val u phi
            all_goals (try rfl)
            all_goals (rw [hru, hwu, hp] at hu2; contradiction)
          rw [hw]; rfl

private theorem natBeqRefl : ∀ k : Nat, (k == k) = true
  | 0 => rfl
  | k + 1 => natBeqRefl k

theorem t15_double_copy_strictly_irreflexive (n : Nat) (rel : Nat → Nat → Bool) :
    let rel2 : Nat → Nat → Bool := fun x y =>
      if x / 2 == y / 2 then (!(x % 2 == y % 2)) && rel (x / 2) (x / 2)
      else (x / 2 < n) && (y / 2 < n) && rel (x / 2) (y / 2)
    ∀ x : Nat, rel2 x x = false := by
  intro rel2 x
  dsimp [rel2]
  rw [natBeqRefl (x / 2), natBeqRefl (x % 2)]
  rfl

-- M1 (Reflexive, line 850)
def relM1 (w u : Nat) : Bool := w == u || w == 0
def valM1 (x w : Nat) : Bool :=
  match x with
  | 0 => w == 0
  | 1 => w == 1
  | _ => false

theorem t16_refl_M1_counterexample :
    And (eval 3 relM1 valM1 0
          (MForm.imp (MForm.and (MForm.wdelta (MForm.var 0))
                     (MForm.and (MForm.wdelta (MForm.imp (MForm.var 0) (MForm.var 1))) (MForm.var 0)))
                     (MForm.wdelta (MForm.var 1))) = false)
        (allLt 3 (fun w => relM1 w w) = true) := by
  constructor <;> decide

-- M2 (line 857 repaired with reflexive loops on w2=0 and v2=1 so transitivity actually holds!)
def relM2Trans (w _ : Nat) : Bool := (w == 0 || w == 1)
def valM2 (x w : Nat) : Bool :=
  match x with
  | 0 => w == 0
  | _ => false

theorem t17_trans_M2_fixed_counterexample :
    And (eval 3 relM2Trans valM2 0
          (MForm.imp (MForm.wdelta (MForm.var 0))
                     (MForm.wdelta (MForm.or (MForm.wdelta (MForm.var 0)) (MForm.var 1)))) = false)
        (allLt 3 (fun w => allLt 3 (fun u => allLt 3 (fun v =>
          !(relM2Trans w u && relM2Trans u v) || relM2Trans w v))) = true) := by
  constructor <;> decide

-- M3 (Euclidean, line 865)
def relM3Eucl (_ u : Nat) : Bool := (u == 1 || u == 2)
def valM3 (x w : Nat) : Bool :=
  match x with
  | 0 => w == 1
  | 1 => w == 2
  | _ => false

theorem t18_eucl_M3_counterexample :
    And (eval 3 relM3Eucl valM3 0
          (MForm.imp (MForm.neg (MForm.wdelta (MForm.var 0)))
                     (MForm.wdelta (MForm.or (MForm.neg (MForm.wdelta (MForm.var 0))) (MForm.var 1)))) = false)
        (allLt 3 (fun w => allLt 3 (fun u => allLt 3 (fun v =>
          !(relM3Eucl w u && relM3Eucl w v) || relM3Eucl u v))) = true) := by
  constructor <;> decide

-- 6. Irreflexivization Class Identity & Non-Modal Self-Loop Insensitivity
theorem t19_irreflRel_idempotent (rel : Nat → Nat → Bool) (w u : Nat) :
    irreflRel (irreflRel rel) w u = irreflRel rel w u := by
  dsimp [irreflRel]
  cases rel w u <;> cases (w == u) <;> rfl

theorem t20_irreflRel_adds_removes_loops_invariant (rel1 rel2 : Nat → Nat → Bool)
    (hoff : ∀ w u : Nat, (w == u) = false → rel1 w u = rel2 w u) :
    ∀ w u : Nat, irreflRel rel1 w u = irreflRel rel2 w u := by
  intro w u
  dsimp [irreflRel]
  cases heq : (w == u) with
  | true =>
      cases rel1 w u <;> cases rel2 w u <;> rfl
  | false =>
      rw [hoff w u heq]

end StrongContingencyModalLogic
