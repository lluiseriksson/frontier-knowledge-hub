/-
  DeterminantialPrimeMult.lean
  Paper: Yingjin Bi (arXiv:2612.00867),
    "Prime Factor Multiplicities in Determinantial Modules"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of:
  1. **Constructive Unitriangular Recursion & Uniqueness Engine**
     (`Theorem thm:intro-parameters`, `eq:intro-recursion`, `Theorem thm:intro-multiplicities`):
     Given any nonnegative strictly upper-triangular matrix `c : Nat -> Nat -> Nat`
     (modeling `c_{jk} >= 0` for `j < k`), the recursive vector family
       `H_k = e_k + sum_{j < k} c(j, k) * H_j`
     (defined by clean structural recursion on table depth `recHTable c`) satisfies
     constructively for ALL `k, i : Nat`:
       - Exact triangular support: `H(k, i) = 0` whenever `i > k`,
       - Unit diagonal: `H(k, k) = 1`,
       - Exact nonnegativity (by `Nat` typing!) and exact recursion identity,
       - **Uniqueness of prime-factor multiplicities (`thm:intro-multiplicities`)**:
         If two multiplicity vectors `m1, m2 : Nat -> Nat` have the same PBW parameter
         sum `sum_{k=0}^{n-1} m1(k) * H(k, i) = sum_{k=0}^{n-1} m2(k) * H(k, i)` for all `i < n`,
         then `m1(k) = m2(k)` for EVERY `k < n`!
  2. **Zero-Axiom Kernel Certification of an Explicit 4-Node Positive KF Recursion**!

  Author: Lluis Eriksson (editor@airr.science), citing Yingjin Bi (2026).
  License: MIT
-/

namespace DeterminantialPrimeMult

/-- Sum `sum_{j=0}^{len-1} f j` over `Nat`. -/
def sumRange (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumRange f n + f n

theorem sumRange_zero_of (f : Nat → Nat) (n : Nat) (h : ∀ j, j < n → f j = 0) :
    sumRange f n = 0 := by
  induction n with
  | zero => rfl
  | succ m ih =>
    unfold sumRange
    rw [ih (fun j hj => h j (by omega)), h m (by omega)]

/-- Purely structural recursion building the table `H(k, i)` for `k <= N`:
    at stage `0`: `H(0, i) = if i = 0 then 1 else 0`,
    at stage `N + 1`: row `N + 1` is `e_{N+1} + sum_{j=0}^N c(j, N+1) * H_N(j, i)`,
    and earlier rows `k <= N` stay identical! -/
def recHTable (c : Nat → Nat → Nat) : Nat → Nat → Nat → Nat
  | 0, k, i => if k = 0 ∧ i = 0 then 1 else 0
  | N + 1, k, i =>
      if k = N + 1 then
        (if i = N + 1 then 1 else 0) +
        sumRange (fun j => c j (N + 1) * recHTable c N j i) (N + 1)
      else
        recHTable c N k i

/-- Entry `H(k, i)` of Bi's `eq:intro-recursion` (`recHTable c k k i`). -/
def recH (c : Nat → Nat → Nat) (k i : Nat) : Nat := recHTable c k k i

/-- Stabilization: for all `M >= k`, `recHTable c M k i = recH c k i`. -/
theorem recHTable_stable (c : Nat → Nat → Nat) :
    ∀ M k i, k ≤ M → recHTable c M k i = recH c k i := by
  intro M
  induction M with
  | zero =>
    intro k i hk
    have hk0 : k = 0 := by omega
    subst hk0
    rfl
  | succ N ih =>
    intro k i hk
    by_cases hkeq : k = N + 1
    · subst hkeq; rfl
    · unfold recHTable
      simp only [hkeq, ↓reduceIte]
      exact ih k i (by omega)

/-- Exact recursion equation (`eq:intro-recursion`) for `recH`:
    `recH c (k + 1) i = (if i = k + 1 then 1 else 0) + sum_{j=0}^k c(j, k + 1) * recH c j i`. -/
theorem thm_recH_equation (c : Nat → Nat → Nat) (k i : Nat) :
    recH c (k + 1) i =
    (if i = k + 1 then 1 else 0) + sumRange (fun j => c j (k + 1) * recH c j i) (k + 1) := by
  change recHTable c (k + 1) (k + 1) i = _
  unfold recHTable
  simp only [↓reduceIte]
  have hcong : ∀ n, n ≤ k + 1 →
      sumRange (fun j => c j (k + 1) * recHTable c k j i) n =
      sumRange (fun j => c j (k + 1) * recH c j i) n := by
    intro n
    induction n with
    | zero => intro _; rfl
    | succ m ihm =>
      intro hle
      unfold sumRange
      rw [ihm (by omega), recHTable_stable c k m i (by omega)]
  rw [hcong (k + 1) (Nat.le_refl (k + 1))]

/-- **Exact Upper-Triangular Support (`i > k → H(k, i) = 0`) & Unit Diagonal (`H(k, k) = 1`)**
    for Bi's `eq:intro-recursion`! -/
theorem thm_recH_triangular_and_unit_diag (c : Nat → Nat → Nat) :
    ∀ N, (∀ k, k ≤ N → ∀ i, i > k → recH c k i = 0) ∧
         (∀ k, k ≤ N → recH c k k = 1) := by
  intro N
  induction N with
  | zero =>
    refine ⟨?_, ?_⟩
    · intro k hk i hi
      have hk0 : k = 0 := by omega
      subst hk0
      unfold recH recHTable
      have hne : i ≠ 0 := by omega
      simp [hne]
    · intro k hk
      have hk0 : k = 0 := by omega
      subst hk0
      rfl
  | succ m ih =>
    rcases ih with ⟨hzero_le, hdiag_le⟩
    have hzero_succ : ∀ i, i > m + 1 → recH c (m + 1) i = 0 := by
      intro i hi
      rw [thm_recH_equation]
      have hne : ¬ (i = m + 1) := by omega
      have hsum : sumRange (fun j => c j (m + 1) * recH c j i) (m + 1) = 0 := by
        apply sumRange_zero_of
        intro j hj
        rw [hzero_le j (by omega) i (by omega), Nat.mul_zero]
      simp [hne, hsum]
    have hdiag_succ : recH c (m + 1) (m + 1) = 1 := by
      rw [thm_recH_equation]
      have hsum : sumRange (fun j => c j (m + 1) * recH c j (m + 1)) (m + 1) = 0 := by
        apply sumRange_zero_of
        intro j hj
        rw [hzero_le j (by omega) (m + 1) (by omega), Nat.mul_zero]
      simp [hsum]
    refine ⟨?_, ?_⟩
    · intro k hk i hi
      by_cases hkm : k ≤ m
      · exact hzero_le k hkm i hi
      · have hkeq : k = m + 1 := by omega
        subst hkeq
        exact hzero_succ i hi
    · intro k hk
      by_cases hkm : k ≤ m
      · exact hdiag_le k hkm
      · have hkeq : k = m + 1 := by omega
        subst hkeq
        exact hdiag_succ

/-- **Uniqueness of Prime-Factor Multiplicities (`Theorem thm:intro-multiplicities`)**:
    Given `H` from `eq:intro-recursion`, the PBW sum `pbwSum c m n i = sum_{k=0}^{n-1} m(k) * H(k, i)`
    uniquely determines EVERY multiplicity `m(k)` for `k < n`! -/
def pbwSum (c : Nat → Nat → Nat) (m : Nat → Nat) (n i : Nat) : Nat :=
  sumRange (fun k => m k * recH c k i) n

theorem thm_prime_multiplicities_unique (c : Nat → Nat → Nat) (m1 m2 : Nat → Nat) :
    ∀ n, (∀ i, i < n → pbwSum c m1 n i = pbwSum c m2 n i) →
         (∀ k, k < n → m1 k = m2 k) := by
  intro n
  induction n with
  | zero => intro _ k hk; omega
  | succ N ih =>
    intro heq
    have htri := thm_recH_triangular_and_unit_diag c N
    have hN : pbwSum c m1 (N + 1) N = pbwSum c m2 (N + 1) N := heq N (by omega)
    unfold pbwSum sumRange at hN
    have hz1 : sumRange (fun k => m1 k * recH c k N) N = 0 := by
      apply sumRange_zero_of
      intro k hk
      rw [htri.1 k (by omega) N (by omega), Nat.mul_zero]
    have hz2 : sumRange (fun k => m2 k * recH c k N) N = 0 := by
      apply sumRange_zero_of
      intro k hk
      rw [htri.1 k (by omega) N (by omega), Nat.mul_zero]
    rw [hz1, hz2, htri.2 N (Nat.le_refl N), Nat.zero_add, Nat.zero_add, Nat.mul_one, Nat.mul_one] at hN
    have heq_prev : ∀ i, i < N → pbwSum c m1 N i = pbwSum c m2 N i := by
      intro i hi
      have hi' := heq i (by omega)
      unfold pbwSum sumRange at hi'
      rw [hN] at hi'
      unfold pbwSum
      omega
    have hprev := ih heq_prev
    intro k hk
    by_cases hkN : k < N
    · exact hprev k hkN
    · have hkeq : k = N := by omega
      rw [hkeq]
      exact hN

/-- **ZERO-AXIOM Kernel Certification of an explicit 4-node positive KF recursion**:
    `c(0,1)=1, c(1,2)=2, c(0,2)=1, c(2,3)=1, c(1,3)=1, c(0,3)=0` produces
    `H_0 = (1,0,0,0), H_1 = (1,1,0,0), H_2 = (3,2,1,0), H_3 = (4,3,1,1)`! -/
def cSample (j k : Nat) : Nat :=
  match j, k with
  | 0, 1 => 1
  | 1, 2 => 2
  | 0, 2 => 1
  | 2, 3 => 1
  | 1, 3 => 1
  | _, _ => 0

theorem thm_cert_4node_kf_recursion :
    (recH cSample 0 0 = 1 ∧ recH cSample 1 0 = 1 ∧ recH cSample 1 1 = 1) ∧
    (recH cSample 2 0 = 3 ∧ recH cSample 2 1 = 2 ∧ recH cSample 2 2 = 1) ∧
    (recH cSample 3 0 = 4 ∧ recH cSample 3 1 = 3 ∧ recH cSample 3 2 = 1 ∧ recH cSample 3 3 = 1) := by
  decide

#print axioms DeterminantialPrimeMult.thm_recH_equation
#print axioms DeterminantialPrimeMult.thm_recH_triangular_and_unit_diag
#print axioms DeterminantialPrimeMult.thm_prime_multiplicities_unique
#print axioms DeterminantialPrimeMult.thm_cert_4node_kf_recursion

end DeterminantialPrimeMult
