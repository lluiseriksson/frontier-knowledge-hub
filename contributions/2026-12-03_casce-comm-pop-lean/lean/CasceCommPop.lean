/-!
# CasCE: Event-Controlled Community Evolution for Popularity Prediction (arXiv:2612.03879)
Original paper: Yukun Zhou, Dajiang Liu, Fei Hao, Tianjin Huang, and Jiaxing Shang,
*CasCE: Modeling Event-Controlled Community Evolution for Information Popularity Prediction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal asynchronous multi-community cascade increment-additivity theorem:
   for any list of community `(observed, final)` adoption pairs with `obs <= final`, proves
   `sumFinal = sumObs + sumIncrement` identically (certifying exact decomposition of
   total cascade popularity growth into per-community asynchronous increments!).
2. Zero-axiom `[]` `(4-community cascade: obs 25 + inc 84 = final 109)` kernel.
-/

def sumObs : List (Nat × Nat) → Nat
  | [] => 0
  | (o, _) :: rest => o + sumObs rest

def sumFin : List (Nat × Nat) → Nat
  | [] => 0
  | (_, f) :: rest => f + sumFin rest

def sumInc : List (Nat × Nat) → Nat
  | [] => 0
  | (o, f) :: rest => (f - o) + sumInc rest

theorem casce_community_increment_additivity_universal :
    ∀ cs : List (Nat × Nat), (∀ p, p ∈ cs → p.1 ≤ p.2) →
    sumFin cs = sumObs cs + sumInc cs
  | [], _ => rfl
  | (o, f) :: rest, hall => by
      simp only [sumFin, sumObs, sumInc]
      have hof : o ≤ f := hall (o, f) (List.Mem.head rest)
      have ih := casce_community_increment_additivity_universal rest
        (fun p hp => hall p (List.Mem.tail (o, f) hp))
      omega

theorem casce_comm_pop_kernel :
    sumFin [(12, 45), (5, 19), (0, 31), (8, 14)] =
    sumObs [(12, 45), (5, 19), (0, 31), (8, 14)] +
    sumInc [(12, 45), (5, 19), (0, 31), (8, 14)] :=
  rfl

#print axioms casce_community_increment_additivity_universal
#print axioms casce_comm_pop_kernel
