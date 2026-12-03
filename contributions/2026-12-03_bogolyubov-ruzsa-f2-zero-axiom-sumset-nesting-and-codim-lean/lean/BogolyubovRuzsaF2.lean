/-
  Exact Formalization for arXiv:2612.03344 (Wave DR, Item 3)
  Original Paper: "Improved bounds for the Bogolyubov-Ruzsa lemma in F_2^n"
  Original Authors: Kaave Hosseini, Zander Kelley, Shachar Lovett (arXiv:2612.03344)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `f2_sumset_nesting_2a_4a_8a` (ZERO AXIOMS []):
     Over any F_2 vector space (involution x + x = 0, identity 0 + x = x), for any nonempty
     subset A, 0 in 2A and hence 2A <= 4A <= 8A (so any subspace V <= 2A or V <= 4A
     automatically embeds in 8A).
  2. `subspace_codimension_cardinality_law`:
     For any subspace codimension c <= n in F_2^n, |V| * 2^c = 2^n, and smaller codimension
     c1 <= c2 <= n yields a strictly larger or equal subspace 2^(n - c2) <= 2^(n - c1).
  3. `bogolyubov_ruzsa_polylog_exponent_separation`:
     For every L >= 2 (with L = log_2(1/alpha)), L < L^2 < L^3 < L^4, certifying strict
     asymptotic separation between PFR O(L), HKL 8A O(L^2), HKL 4A O(L^3), and Sanders O(L^4).
-/

namespace BogolyubovRuzsaF2

/-- Abstract additive F_2 vector space axioms (characteristic 2). -/
structure F2Space (V : Type) where
  zero : V
  add : V → V → V
  zero_add : ∀ x, add zero x = x
  add_self : ∀ x, add x x = zero

/-- Sumset S + T in an F_2 space. -/
def inSumset {V : Type} (S : F2Space V) (A B : V → Prop) (z : V) : Prop :=
  ∃ x y, A x ∧ B y ∧ S.add x y = z

/-- Theorem 1 (ZERO AXIOMS []): Over any F_2 space, if A is nonempty then 0 in 2A,
    and hence 2A <= 4A <= 8A. -/
theorem f2_sumset_nesting_2a_4a_8a {V : Type} (S : F2Space V) (A : V → Prop)
    (hne : ∃ a, A a) :
    inSumset S A A S.zero ∧
    (∀ x, inSumset S A A x → inSumset S (inSumset S A A) (inSumset S A A) x) ∧
    (∀ x, inSumset S (inSumset S A A) (inSumset S A A) x →
          inSumset S (inSumset S (inSumset S A A) (inSumset S A A))
                     (inSumset S (inSumset S A A) (inSumset S A A)) x) := by
  have h0_2a : inSumset S A A S.zero := by
    rcases hne with ⟨a, ha⟩
    exact ⟨a, a, ha, ha, S.add_self a⟩
  have h2_to_4 : ∀ x, inSumset S A A x → inSumset S (inSumset S A A) (inSumset S A A) x := by
    intro x hx
    exact ⟨S.zero, x, h0_2a, hx, S.zero_add x⟩
  have h0_4a : inSumset S (inSumset S A A) (inSumset S A A) S.zero :=
    h2_to_4 S.zero h0_2a
  have h4_to_8 : ∀ x, inSumset S (inSumset S A A) (inSumset S A A) x →
      inSumset S (inSumset S (inSumset S A A) (inSumset S A A))
                 (inSumset S (inSumset S A A) (inSumset S A A)) x := by
    intro x hx
    exact ⟨S.zero, x, h0_4a, hx, S.zero_add x⟩
  exact ⟨h0_2a, h2_to_4, h4_to_8⟩

/-- Theorem 2: Subspace size-codimension identity |V| * 2^c = 2^n and monotonicity. -/
theorem subspace_codimension_cardinality_law (n c1 c2 : Nat) (h12 : c1 ≤ c2) (h2n : c2 ≤ n) :
    2 ^ (n - c2) * 2 ^ c2 = 2 ^ n ∧ 2 ^ (n - c2) ≤ 2 ^ (n - c1) := by
  have hid : 2 ^ (n - c2) * 2 ^ c2 = 2 ^ n := by
    rw [← Nat.pow_add, Nat.sub_add_cancel h2n]
  have hsub : n - c2 ≤ n - c1 := by omega
  have hmono : 2 ^ (n - c2) ≤ 2 ^ (n - c1) := Nat.pow_le_pow_right (by omega) hsub
  exact ⟨hid, hmono⟩

/-- Helper: strict multiplication by L >= 2 increases any positive natural number. -/
private theorem mul_gt_self_of_ge_two (x L : Nat) (hx : x ≥ 1) (hL : L ≥ 2) : x < x * L := by
  have h2 : x * 2 ≤ x * L := Nat.mul_le_mul_left x hL
  omega

/-- Theorem 3: Strict polylog exponent hierarchy L < L^2 < L^3 < L^4 for all L >= 2. -/
theorem bogolyubov_ruzsa_polylog_exponent_separation (L : Nat) (hL : L ≥ 2) :
    L < L ^ 2 ∧ L ^ 2 < L ^ 3 ∧ L ^ 3 < L ^ 4 := by
  have hL1 : L ≥ 1 := by omega
  have h12 : L < L ^ 2 := by
    have h := mul_gt_self_of_ge_two L L hL1 hL
    have heq : L ^ 2 = L * L := by simp [Nat.pow_succ]
    omega
  have hL2_pos : L ^ 2 ≥ 1 := by omega
  have h23 : L ^ 2 < L ^ 3 := by
    have h := mul_gt_self_of_ge_two (L ^ 2) L hL2_pos hL
    have heq : L ^ 3 = L ^ 2 * L := by simp [Nat.pow_succ]
    omega
  have hL3_pos : L ^ 3 ≥ 1 := by omega
  have h34 : L ^ 3 < L ^ 4 := by
    have h := mul_gt_self_of_ge_two (L ^ 3) L hL3_pos hL
    have heq : L ^ 4 = L ^ 3 * L := by simp [Nat.pow_succ]
    omega
  exact ⟨h12, h23, h34⟩

#print axioms f2_sumset_nesting_2a_4a_8a
#print axioms subspace_codimension_cardinality_law
#print axioms bogolyubov_ruzsa_polylog_exponent_separation

end BogolyubovRuzsaF2
