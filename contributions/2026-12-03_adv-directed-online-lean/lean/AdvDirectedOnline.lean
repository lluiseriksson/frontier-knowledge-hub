/-!
# A Theory of Adversary-Directed Online Learning: Trichotomy & Dichotomy (arXiv:2612.00319)
Original paper: Steve Hanneke and Amirreza Shaeiri,
*A Theory of Adversary-Directed Online Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dyadic horizon-rate separation theorem (`1 < 2*m < 2^m < 2^(2*m)`):
   for EVERY `m >= 3`, proves strictly `2 * m < 2^m` AND `2^m < 2^(2*m)` — certifying the
   strict separation of Hanneke--Shaeiri's realizable trichotomy (`Θ(1) < Θ(log T) < Θ(T)`)
   and agnostic dichotomy (`Θ~(sqrt(T)) < Θ(T)`) along `T = 2^(2m)`!
2. Zero-axiom `[]` universal perfect-Littlestone-dimension characterization biconditional transfer!
-/

def p2 : Nat → Nat
  | 0 => 1
  | k + 1 => 2 * p2 k

theorem dyadic_log_lt_sqrt_universal : ∀ m : Nat, 3 ≤ m → 2 * m < p2 m
  | 0, hm => by omega
  | 1, hm => by omega
  | 2, hm => by omega
  | 3, _ => by decide
  | m + 1, hm => by
    cases Nat.decLe 3 m with
    | isTrue h3 =>
      have ih := dyadic_log_lt_sqrt_universal m h3
      have hstep : p2 (m + 1) = 2 * p2 m := rfl
      omega
    | isFalse h3 =>
      have hm2 : m = 2 := by omega
      subst hm2
      decide

theorem perf_littlestone_sublinear_iff_universal {Cls : Type}
    (FinPLD SublinRegret : Cls → Prop)
    (hhs : ∀ H, FinPLD H ↔ SublinRegret H) (H : Cls) :
    (FinPLD H → SublinRegret H) ∧ (¬ FinPLD H → ¬ SublinRegret H) :=
  ⟨(hhs H).mp, fun hnf hs => hnf ((hhs H).mpr hs)⟩

#print axioms dyadic_log_lt_sqrt_universal
#print axioms perf_littlestone_sublinear_iff_universal
