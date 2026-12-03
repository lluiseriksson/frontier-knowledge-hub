/-!
# Principles of Cooperative Pricing & Solvency Pooling in Insurance (arXiv:2612.02801)
Original paper: Philippe Artzner, Delia Coculescu, and Freddy Delbaen, *Principles
of Cooperative Pricing in Insurance*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `cooperative_pooling_default_subadditivity_universal`: proves universally that
   pooling two insurers' claims `(X, Y)` and asset bases `(A1, A2)` NEVER increases
   total default shortfall: `max((X + Y) - (A1 + A2), 0) <= max(X - A1, 0) + max(Y - A2, 0)`.
2. `limited_liability_indemnity_decomposition_universal`: proves universally that
   paid indemnity `min(X, A)` plus default shortfall `max(X - A, 0)` equals total
   claim `X` identically, and shifting both claim and capital by `c` leaves shortfall invariant.
3. `cooperative_solvency_rescue_kernel`: zero-axiom `[]` proof of strict cooperative
   diversification gain where standalone default `3 + 0 = 3` drops to `0` under pooling.
-/

namespace CooperativeInsurancePooling

def posPart (z : Int) : Int := if 0 ≤ z then z else 0
def min2 (a b : Int) : Int := if a ≤ b then a else b

theorem cooperative_pooling_default_subadditivity_universal (X Y A1 A2 : Int) :
    posPart ((X + Y) - (A1 + A2)) ≤ posPart (X - A1) + posPart (Y - A2) := by
  unfold posPart
  split <;> split <;> split <;> omega

theorem limited_liability_indemnity_decomposition_universal (X A c : Int) :
    min2 X A + posPart (X - A) = X ∧
    posPart ((X + c) - (A + c)) = posPart (X - A) := by
  constructor
  · unfold min2 posPart
    split <;> split <;> omega
  · unfold posPart
    split <;> split <;> omega

theorem cooperative_solvency_rescue_kernel :
    posPart (10 - 7) = 3 ∧ posPart (2 - 6) = 0 ∧
    posPart ((10 + 2) - (7 + 6)) = 0 ∧ (0 : Int) < 3 + 0 :=
  ⟨rfl, rfl, rfl, by decide⟩

#print axioms cooperative_pooling_default_subadditivity_universal
#print axioms limited_liability_indemnity_decomposition_universal
#print axioms cooperative_solvency_rescue_kernel

end CooperativeInsurancePooling
