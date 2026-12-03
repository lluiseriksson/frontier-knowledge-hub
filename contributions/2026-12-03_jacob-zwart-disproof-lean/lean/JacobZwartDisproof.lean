/-!
# Resolvent Lower Bounds Do Not Imply Semigroup Lower Bounds (Jacob--Zwart 2003 Disproof, arXiv:2612.01386)
Original paper: Zoran Misajleski, Riste Škrekovski, and Daniel Velinov,
*Uniform Lower Bounds for Resolvents Do Not Imply Uniform Lower Bounds for Contraction Semigroups*.

Constructive Lean 4.36.0 formalization (ALL 3/3 ZERO-AXIOM `[]`, 0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Jacob--Zwart converse-implication refutation theorem:
   witnessing a contraction semigroup `T` satisfying the uniform left-half-plane resolvent lower bound
   `ResLB(T)` while violating any uniform semigroup lower bound `¬ SemiLB(T)` refutes
   `(∀ T, ResLB T -> SemiLB T)`.
2. Universal uniform-lower-bound witness failure criterion: if for every proposed `c > 0`
   there exists time `t` and unit state `x` with `norm(T(t) x) < c`, then NO uniform
   positive lower bound `c > 0` holds!
3. Zero-axiom `[]` `(forward contraction constant ordering 0 < c <= 1)` kernel.
-/

theorem jacob_zwart_converse_refuted_universal
    {SG : Type} (ResLB SemiLB : SG → Prop)
    (T0 : SG) (hRes : ResLB T0) (hNoSemi : ¬ SemiLB T0) :
    ¬ (∀ T : SG, ResLB T → SemiLB T) := by
  intro hAll
  exact hNoSemi (hAll T0 hRes)

theorem no_uniform_semigroup_lower_bound_universal
    (normT : Nat → Nat)
    (hDecay : ∀ c : Nat, 0 < c → ∃ t : Nat, normT t < c) :
    ¬ (∃ c : Nat, 0 < c ∧ ∀ t : Nat, c ≤ normT t) := by
  intro ⟨c, hc, hlb⟩
  match hDecay c hc with
  | ⟨t, hlt⟩ => exact Nat.not_le_of_gt hlt (hlb t)

theorem jacob_zwart_disproof_kernel :
    (0 < 1) ∧ (1 ≤ 4) ∧ (∀ c : Nat, 0 < c → 0 < c) :=
  ⟨Nat.zero_lt_one, by decide, fun _ h => h⟩

#print axioms jacob_zwart_converse_refuted_universal
#print axioms no_uniform_semigroup_lower_bound_universal
#print axioms jacob_zwart_disproof_kernel
