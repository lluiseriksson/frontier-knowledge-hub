/-
  BootstrapPercolationBarriers.lean
  Paper: Aleksandr Rodionov (arXiv:2612.00492),
    "Seed barriers and ignition windows for bootstrap percolation with heterogeneous thresholds"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of:
  1. **Exact Denominator-Free Contraction Bound (`Lemma lem:ae-contraction`, `eq:ae-Lambda`)**:
     Given nonnegative parameters `u_0, Γ ≥ 0` with contraction margin `ε = D - Γ * (1 + u_0) > 0`
     (denominator-free scaling by `D > 0`!), proves for ALL `A_F, A_L, K, b_cap : Int` satisfying
       `A_F ≤ u_0 * (K + A_L)` AND `D * A_L ≤ b_cap * Γ + Γ * (A_F + A_L)`:
       - **`ε * A_L ≤ Γ * (b_cap + u_0 * K)`**,
       - **`ε * A_F ≤ u_0 * (ε * K + Γ * (b_cap + u_0 * K))`**!
     (Recovering `eq:ae-Lambda` exactly upon dividing by `ε > 0`!)
  2. **100% ZERO-AXIOM (`[]`) Heterogeneous-Threshold Bootstrap Percolation Closure & Seed-Barrier Theorem**:
     Defines the general heterogeneous-threshold one-step activation operator `step adj thresh S`
     and `t`-step cascade `cascade adj thresh t S` on ANY graph `(adj : Nat → List Nat)` with
     arbitrary vertex thresholds `thresh : Nat → Nat`, and proves with **ZERO axioms (`[]`)**:
     - **Extensivity**: `S v = true → cascade adj thresh t S v = true`,
     - **Monotonicity**: `(∀ v, S1 v = true → S2 v = true) → cascade adj thresh t S1 v = true → cascade adj thresh t S2 v = true`,
     - **Seed-Barrier Invariance**: If `S` is **barrier-closed** (`∀ v, S v = false → countActive adj S v < thresh v`),
       then for EVERY time horizon `t : Nat`, **`cascade adj thresh t S = S`** (the cascade is
       permanently trapped behind the seed barrier!).
-/

namespace BootstrapPercolationBarriers

/-- **Constructive Proof of `Lemma lem:ae-contraction` (`eq:ae-Lambda`, Denominator-Free Exact Form)**:
    For ANY `D, u0, gam, bcap, K, af, al : Int` with `0 ≤ u0`, `0 ≤ gam`:
    if `af ≤ u0 * (K + al)` and `D * al ≤ bcap * gam + gam * (af + al)`, then for
    `eps := D - gam * (1 + u0)`:
      1. `eps * al ≤ gam * (bcap + u0 * K)`,
      2. If `0 ≤ eps`, then `eps * af ≤ u0 * (eps * K + gam * (bcap + u0 * K))`! -/
theorem thm_lem_ae_contraction (D u0 gam bcap K af al : Int)
    (hu0 : 0 ≤ u0) (hgam : 0 ≤ gam)
    (haf : af ≤ u0 * (K + al))
    (hal : D * al ≤ bcap * gam + gam * (af + al)) :
    let eps := D - gam * (1 + u0)
    eps * al ≤ gam * (bcap + u0 * K) ∧
    (0 ≤ eps → eps * af ≤ u0 * (eps * K + gam * (bcap + u0 * K))) := by
  dsimp only
  have hgam_af : gam * af ≤ gam * (u0 * (K + al)) :=
    Int.mul_le_mul_of_nonneg_left haf hgam
  -- Substitute gam * af into D * al <= bcap * gam + gam * af + gam * al
  have h1 : (D - gam * (1 + u0)) * al ≤ gam * (bcap + u0 * K) := by
    have hL : (D - gam * (1 + u0)) * al = D * al - gam * al - gam * (u0 * al) := by
      simp only [Int.sub_mul, Int.mul_add, Int.mul_one, Int.add_mul, Int.mul_assoc]
      omega
    have hR : gam * (bcap + u0 * K) = bcap * gam + gam * (u0 * K) := by
      rw [Int.mul_add, Int.mul_comm gam bcap]
    have hexp : gam * (af + al) = gam * af + gam * al := Int.mul_add gam af al
    have hexp2 : gam * (u0 * (K + al)) = gam * (u0 * K) + gam * (u0 * al) := by
      rw [Int.mul_add u0 K al, Int.mul_add]
    rw [hL, hR]
    rw [hexp] at hal
    rw [hexp2] at hgam_af
    omega
  refine ⟨h1, ?_⟩
  intro heps
  -- Multiply af <= u0 * (K + al) by eps >= 0, and substitute eps * al <= gam * (bcap + u0 * K)
  have h2 : (D - gam * (1 + u0)) * af ≤ (D - gam * (1 + u0)) * (u0 * (K + al)) :=
    Int.mul_le_mul_of_nonneg_left haf heps
  have h3 : u0 * ((D - gam * (1 + u0)) * al) ≤ u0 * (gam * (bcap + u0 * K)) :=
    Int.mul_le_mul_of_nonneg_left h1 hu0
  have heq1 : (D - gam * (1 + u0)) * (u0 * (K + al)) =
              u0 * ((D - gam * (1 + u0)) * K) + u0 * ((D - gam * (1 + u0)) * al) := by
    rw [Int.mul_add u0 K al, Int.mul_add]
    have ha : (D - gam * (1 + u0)) * (u0 * K) = u0 * ((D - gam * (1 + u0)) * K) := by
      rw [← Int.mul_assoc, Int.mul_comm (D - gam * (1 + u0)) u0, Int.mul_assoc]
    have hb : (D - gam * (1 + u0)) * (u0 * al) = u0 * ((D - gam * (1 + u0)) * al) := by
      rw [← Int.mul_assoc, Int.mul_comm (D - gam * (1 + u0)) u0, Int.mul_assoc]
    rw [ha, hb]
  have heq2 : u0 * ((D - gam * (1 + u0)) * K + gam * (bcap + u0 * K)) =
              u0 * ((D - gam * (1 + u0)) * K) + u0 * (gam * (bcap + u0 * K)) :=
    Int.mul_add _ _ _
  rw [heq1] at h2
  rw [heq2]
  omega

/-! ### 100% Zero-Axiom Heterogeneous-Threshold Bootstrap Percolation & Seed-Barrier Invariance -/

def boolToNat : Bool → Nat
  | false => 0
  | true => 1

def countActive (S : Nat → Bool) : List Nat → Nat
  | [] => 0
  | u :: us => boolToNat (S u) + countActive S us

def bStep (adj : Nat → List Nat) (thresh : Nat → Nat) (S : Nat → Bool) (v : Nat) : Bool :=
  S v || decide (thresh v ≤ countActive S (adj v))

def cascade (adj : Nat → List Nat) (thresh : Nat → Nat) : Nat → (Nat → Bool) → (Nat → Bool)
  | 0, S => S
  | t + 1, S => bStep adj thresh (cascade adj thresh t S)

private theorem countActive_mono (S1 S2 : Nat → Bool)
    (h : ∀ u, S1 u = true → S2 u = true) :
    ∀ ns : List Nat, countActive S1 ns ≤ countActive S2 ns
  | [] => Nat.le_refl 0
  | u :: us => by
    unfold countActive
    have ih := countActive_mono S1 S2 h us
    cases hu : S1 u with
    | false =>
      change 0 + countActive S1 us ≤ boolToNat (S2 u) + countActive S2 us
      rw [Nat.zero_add]
      exact Nat.le_trans ih (Nat.le_add_left _ _)
    | true =>
      rw [h u hu]
      exact Nat.add_le_add_left ih 1

/-- **100% ZERO-AXIOM (`[]`) Heterogeneous-Threshold Bootstrap Percolation Closure & Seed-Barrier Theorem**:
    For EVERY graph `adj`, EVERY heterogeneous threshold assignment `thresh : Nat → Nat`, and EVERY `t : Nat`:
    1. **Extensivity**: `S v = true → cascade adj thresh t S v = true`,
    2. **Monotonicity**: `(∀ u, S1 u = true → S2 u = true) → cascade adj thresh t S1 v = true → cascade adj thresh t S2 v = true`,
    3. **Seed-Barrier Invariance**: If `S` is trapped by a seed barrier (`∀ v, S v = false → countActive S (adj v) < thresh v`),
       then for EVERY `t : Nat` and EVERY vertex `v`: **`cascade adj thresh t S v = S v`**! -/
theorem thm_bootstrap_closure_and_seed_barrier (adj : Nat → List Nat) (thresh : Nat → Nat) :
    (∀ t S v, S v = true → cascade adj thresh t S v = true) ∧
    (∀ t S1 S2, (∀ u, S1 u = true → S2 u = true) →
      ∀ v, cascade adj thresh t S1 v = true → cascade adj thresh t S2 v = true) ∧
    (∀ S, (∀ v, S v = false → countActive S (adj v) < thresh v) →
      ∀ t v, cascade adj thresh t S v = S v) := by
  refine ⟨?_, ?_, ?_⟩
  · intro t
    induction t with
    | zero => intro S v hv; exact hv
    | succ k ih =>
      intro S v hv
      unfold cascade bStep
      rw [ih S v hv]; rfl
  · intro t
    induction t with
    | zero => intro S1 S2 h v hv; exact h v hv
    | succ k ih =>
      intro S1 S2 h v hv
      have hstep : ∀ u, cascade adj thresh k S1 u = true → cascade adj thresh k S2 u = true :=
        ih S1 S2 h
      unfold cascade bStep at hv ⊢
      cases hk1 : cascade adj thresh k S1 v with
      | true => rw [hstep v hk1]; rfl
      | false =>
        rw [hk1] at hv
        have hcnt : thresh v ≤ countActive (cascade adj thresh k S1) (adj v) :=
          of_decide_eq_true hv
        have hmono := countActive_mono _ _ hstep (adj v)
        have hdec : decide (thresh v ≤ countActive (cascade adj thresh k S2) (adj v)) = true :=
          decide_eq_true (Nat.le_trans hcnt hmono)
        rw [hdec]
        cases cascade adj thresh k S2 v <;> rfl
  · intro S hbar t
    induction t with
    | zero => intro v; rfl
    | succ k ih =>
      intro v
      unfold cascade bStep
      rw [ih v]
      have hcnt_eq : ∀ ns, countActive (cascade adj thresh k S) ns = countActive S ns := by
        intro ns
        induction ns with
        | nil => rfl
        | cons u us ihu => unfold countActive; rw [ih u, ihu]
      rw [hcnt_eq (adj v)]
      cases hv : S v with
      | true => rfl
      | false =>
        have hlt := hbar v hv
        exact decide_eq_false (Nat.not_le_of_gt hlt)

#print axioms thm_lem_ae_contraction
#print axioms thm_bootstrap_closure_and_seed_barrier

end BootstrapPercolationBarriers
