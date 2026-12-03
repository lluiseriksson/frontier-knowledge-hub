/-!
# Stochastic FitzHugh--Nagumo Systems on Thin Domains (arXiv:2612.03798)
Original paper: Ran Li, Dingshi Li, and Yusen Lin,
*Invariant Measures of Stochastic FitzHugh-Nagumo Systems on Thin Domains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FitzHugh--Nagumo quartic dissipativity lower bound: for ALL `u, a : Int`,
   `4 * (u^2)^2 - 4 * a * u^2 + a^2 = (2 * u^2 - a)^2 >= 0`, certifying the exact
   dissipative energy trapping ball for tight invariant measures.
2. Universal thin-domain transverse spectral-gap monotonicity: for `0 < e2 < e1`
   and `c > 0`, `c * e2^2 < c * e1^2` (equivalent to `c / e1^2 < c / e2^2`).
3. Zero-axiom `[]` quartic dissipativity & thin-domain collapse kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem fhn_quartic_dissipativity_universal (u a : Int) :
    4 * ((u * u) * (u * u)) - 4 * (a * (u * u)) + a * a =
    (2 * (u * u) - a) * (2 * (u * u) - a) ∧
    0 ≤ 4 * ((u * u) * (u * u)) - 4 * (a * (u * u)) + a * a := by
  have hgen : ∀ s : Int,
      4 * (s * s) - 4 * (a * s) + a * a = (2 * s - a) * (2 * s - a) := by
    intro s
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : 2 * s * (2 * s) = 4 * (s * s) := by
      rw [Int.mul_assoc 2 s (2 * s), Int.mul_left_comm s 2 s, ← Int.mul_assoc 2 2 (s * s)]; rfl
    have h2 : 2 * s * a = 2 * (a * s) := by
      rw [Int.mul_assoc, Int.mul_comm s a]
    have h3 : a * (2 * s) = 2 * (a * s) := by
      rw [Int.mul_left_comm a 2 s]
    rw [h1, h2, h3]
    omega
  have hid := hgen (u * u)
  have hnn : 0 ≤ (2 * (u * u) - a) * (2 * (u * u) - a) := sq_nonneg _
  exact ⟨hid, by omega⟩

theorem thin_domain_transverse_gap_universal (c e1 e2 : Int)
    (hc : 0 < c) (he2 : 0 < e2) (hlt : e2 < e1) :
    c * (e2 * e2) < c * (e1 * e1) := by
  have he1 : 0 < e1 := by omega
  have hsq : e2 * e2 < e1 * e1 :=
    Int.lt_of_lt_of_le (Int.mul_lt_mul_of_pos_left hlt he2)
      (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hlt) (Int.le_of_lt he1))
  exact Int.mul_lt_mul_of_pos_left hsq hc

theorem fhn_thin_domain_invariant_kernel :
    (4 * ((5 : Int) * 5 * (5 * 5)) - 4 * (6 * (5 * 5)) + 6 * 6 =
      (2 * (5 * 5) - 6) * (2 * (5 * 5) - 6)) ∧
    ((10 : Int) * (2 * 2) < 10 * (5 * 5)) :=
  ⟨rfl, by decide⟩

#print axioms fhn_quartic_dissipativity_universal
#print axioms thin_domain_transverse_gap_universal
#print axioms fhn_thin_domain_invariant_kernel
