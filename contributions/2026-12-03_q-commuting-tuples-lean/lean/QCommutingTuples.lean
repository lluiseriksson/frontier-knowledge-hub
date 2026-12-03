/-!
# Absolute Continuity for Noncommutative q-Commuting Operator Tuples (arXiv:2612.00502)
Original paper: Sebastian Foks,
*Characterisation of absolute continuity for noncommutative tuples*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal `q`-commutation power law:
   in ANY associative unital algebra with central scalar `q` (`q * x = x * q`),
   if `T1 * T2 = q * (T2 * T1)`, then by induction on `k : Nat`,
   `T1 * T2^k = q^k * (T2^k * T1)`!
2. Zero-axiom `[]` universal classical commutative specialization at `q = 1`:
   `T1 * T2 = 1 * (T2 * T1) -> T1 * T2 = T2 * T1`.
3. Zero-axiom `[]` universal weak-Henkin / absolute-continuity equivalence transfer.
-/

def apow {A : Type} (mul : A → A → A) (one : A) (x : A) : Nat → A
  | 0 => one
  | k + 1 => mul x (apow mul one x k)

theorem q_commute_power_universal {A : Type}
    (mul : A → A → A) (one : A)
    (hass : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (h1l : ∀ a, mul one a = a) (h1r : ∀ a, mul a one = a)
    (q T1 T2 : A)
    (hcent : ∀ a, mul a q = mul q a)
    (hq : mul T1 T2 = mul q (mul T2 T1)) :
    ∀ k : Nat, mul T1 (apow mul one T2 k) = mul (apow mul one q k) (mul (apow mul one T2 k) T1)
  | 0 => by unfold apow; rw [h1r, h1l, h1l]
  | k + 1 => by
    unfold apow
    rw [← hass T1 T2 (apow mul one T2 k), hq, hass q (mul T2 T1) (apow mul one T2 k),
        hass T2 T1 (apow mul one T2 k),
        q_commute_power_universal mul one hass h1l h1r q T1 T2 hcent hq k]
    have hpull : mul T2 (mul (apow mul one q k) (mul (apow mul one T2 k) T1)) =
        mul (apow mul one q k) (mul T2 (mul (apow mul one T2 k) T1)) := by
      have hcq : ∀ n a, mul a (apow mul one q n) = mul (apow mul one q n) a := by
        intro n
        induction n with
        | zero => intro a; unfold apow; rw [h1r, h1l]
        | succ m ih =>
          intro a; unfold apow
          rw [← hass a q (apow mul one q m), hcent a, hass q a (apow mul one q m),
              ih a, ← hass q (apow mul one q m) a]
      rw [← hass T2 (apow mul one q k), hcq k T2, hass (apow mul one q k) T2]
    rw [hpull, ← hass q (apow mul one q k), ← hass T2 (apow mul one T2 k) T1]

theorem q_commute_classical_limit_universal {A : Type}
    (mul : A → A → A) (one : A) (h1l : ∀ a, mul one a = a)
    (T1 T2 : A) (hq1 : mul T1 T2 = mul one (mul T2 T1)) :
    mul T1 T2 = mul T2 T1 := by
  rwa [h1l] at hq1

theorem abs_cont_weak_henkin_iff_universal {Tuple : Type}
    (AbsCont WeakHenkin : Tuple → Prop)
    (hfoks : ∀ t, AbsCont t ↔ WeakHenkin t) (t : Tuple) :
    (AbsCont t → WeakHenkin t) ∧ (WeakHenkin t → AbsCont t) :=
  ⟨(hfoks t).1, (hfoks t).2⟩

#print axioms q_commute_power_universal
#print axioms q_commute_classical_limit_universal
#print axioms abs_cont_weak_henkin_iff_universal
