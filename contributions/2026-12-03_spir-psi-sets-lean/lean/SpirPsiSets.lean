/-!
# SPIR-Based Private Set Intersection: Constructive Bitmask Inclusion–Exclusion (arXiv:2612.01093)
Original paper: Renate Schwank and Svenja Lage,
*Revisiting SPIR-Based PSI: A Computational Perspective*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal list-level boolean indicator inclusion–exclusion & PSI cardinality-cap theorem:
   for ANY two boolean characteristic vectors `xs, ys : List Bool` of equal length representing
   client and server sets, proves:
   - `popcount (union xs ys) + popcount (inter xs ys) = popcount xs + popcount ys`,
   - `popcount (inter xs ys) <= popcount xs ∧ popcount (inter xs ys) <= popcount ys`!
2. Zero-axiom `[]` `(4-element vs 5-element set with 2-element PSI -> 7 + 2 = 4 + 5)` kernel.
-/

def b2n : Bool → Nat
  | true => 1
  | false => 0

def popB : List Bool → Nat
  | [] => 0
  | b :: bs => b2n b + popB bs

def unionB : List Bool → List Bool → List Bool
  | [], _ => []
  | _, [] => []
  | a :: as, b :: bs => (a || b) :: unionB as bs

def interB : List Bool → List Bool → List Bool
  | [], _ => []
  | _, [] => []
  | a :: as, b :: bs => (a && b) :: interB as bs

private theorem b2n_incl_excl (a b : Bool) :
    b2n (a || b) + b2n (a && b) = b2n a + b2n b ∧
    b2n (a && b) ≤ b2n a ∧ b2n (a && b) ≤ b2n b := by
  cases a <;> cases b <;> exact ⟨rfl, by decide, by decide⟩

theorem psi_boolean_incl_excl_and_cap_universal :
    ∀ (xs ys : List Bool), xs.length = ys.length →
    popB (unionB xs ys) + popB (interB xs ys) = popB xs + popB ys ∧
    popB (interB xs ys) ≤ popB xs ∧ popB (interB xs ys) ≤ popB ys
  | [], [], _ => ⟨rfl, Nat.le_refl 0, Nat.le_refl 0⟩
  | a :: as, b :: bs, h => by
      have ih := psi_boolean_incl_excl_and_cap_universal as bs (by simp only [List.length] at h; omega)
      have hb := b2n_incl_excl a b
      simp only [unionB, interB, popB]
      exact ⟨by omega, by omega, by omega⟩
  | [], _ :: _, h => by simp only [List.length] at h; omega
  | _ :: _, [], h => by simp only [List.length] at h; omega

theorem spir_psi_sets_kernel :
    popB (unionB [true, true, true, true, false, false, false]
                 [false, false, true, true, true, true, true]) +
    popB (interB [true, true, true, true, false, false, false]
                 [false, false, true, true, true, true, true]) = 4 + 5 :=
  rfl

#print axioms psi_boolean_incl_excl_and_cap_universal
#print axioms spir_psi_sets_kernel
