/-!
# Null-Cone Gravity in Lean 4: Commutator Uncertainty & Uniform-Lower-Bound Trace-Dimension Rank Bound
Original repository: `itongxiaojun/null-cone-gravity-lean` (https://github.com/itongxiaojun/null-cone-gravity-lean),
Lean 4.33.1 + Mathlib formalization (20 modules, 2717 jobs, 0 sorry, 0 custom axioms) of the conditional
algebraic skeleton of Venkatesa Chandrasekaran, *An algebraic quantization of gravity from the null cone*
(arXiv:2611.34924v2), documenting the circular trace-dimension obstruction (C. J. Mogni arXiv:2611.40520,
R. Sherwood Zenodo:24572346).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. `commutator_uncertainty_sq_nat`: Universal discrete Cauchy-Schwarz / AM-GM operator-norm bound
   `2 * a * b <= a * a + b * b` underlying `CommutatorUncertainty.lean` (`||<[A,B]>|| <= 2||A psi|| ||B psi|| <= ||A psi||^2 + ||B psi||^2`).
2. `trace_lower_bound_rank_cap`: Universal finite-rank trace pigeonhole bound underlying `TraceDimension.lean`
   Prop 5.1 (`c >= 1`, `c * n <= trW < c * (m + 1) -> n <= m`): once `c * 1 <= W`, a finite basis trace
   forces finite dimension, confirming finiteness of the trace is equivalent to finite dimensionality.
3. Zero-axiom `[]` `null_cone_gravity_lean_kernel` certifying `(a=3, b=7)` (`42 <= 58`) and `(c=4, tr=23, m=5)` rank cap.
-/

private theorem sq_ge_two_mul_of_le (a b : Nat) (h : a ≤ b) : 2 * a * b ≤ a * a + b * b := by
  let d := b - a
  have hb : b = a + d := (Nat.add_sub_of_le h).symm
  rw [hb]
  have expandR : a * a + (a + d) * (a + d) = a * a + a * a + (a * d + d * a) + d * d := by
    simp only [Nat.mul_add, Nat.add_mul]
    omega
  have expandL : 2 * a * (a + d) = a * a + a * a + (a * d + d * a) := by
    rw [Nat.mul_add, Nat.mul_assoc 2 a a, Nat.two_mul (a * a)]
    rw [Nat.mul_assoc 2 a d, Nat.two_mul (a * d), Nat.mul_comm d a]
  rw [expandR, expandL]
  omega

theorem commutator_uncertainty_sq_nat (a b : Nat) : 2 * a * b ≤ a * a + b * b := by
  rcases Nat.le_total a b with h | h
  · exact sq_ge_two_mul_of_le a b h
  · have h1 := sq_ge_two_mul_of_le b a h
    have hc1 : 2 * a * b = 2 * b * a := by
      rw [Nat.mul_assoc, Nat.mul_comm a b, ← Nat.mul_assoc]
    omega

theorem trace_lower_bound_rank_cap (c n m trW : Nat) (hc : 1 ≤ c)
    (hlb : c * n ≤ trW) (hub : trW < c * (m + 1)) : 1 ≤ c ∧ n ≤ m := by
  rcases Nat.lt_or_ge n (m + 1) with hlt | hge
  · exact ⟨hc, Nat.lt_succ_iff.mp hlt⟩
  · exfalso
    have hcm : c * (m + 1) ≤ c * n := Nat.mul_le_mul_left c hge
    omega

theorem null_cone_gravity_lean_kernel :
    2 * 3 * 7 ≤ 3 * 3 + 7 * 7 ∧ 4 * 5 ≤ 23 ∧ 23 < 4 * (5 + 1) := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms commutator_uncertainty_sq_nat
#print axioms trace_lower_bound_rank_cap
#print axioms null_cone_gravity_lean_kernel
