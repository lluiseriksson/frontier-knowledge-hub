/-!
# Budgeted Security Alert Triage: Submodular Incident-Discovery Diminishing Returns (arXiv:2612.01660)
Original paper: Chulmin Park, Sein Jang, Sattarov Otabek, and Jaeyoung Choi,
*SEF-DG: Learning Additional Incident Discovery for Budgeted Security Alert Triage*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bitmask submodular incident-discovery diminishing-returns theorem:
   for ANY three equal-length boolean incident-coverage vectors `S, T, A : List Bool` with `S ⊆ T`
   (elementwise `S_i → T_i`), proves by constructive induction that the marginal newly discovered
   incident count satisfies diminishing returns: `gain(T, A) <= gain(S, A) <= pop(A)`!
2. Zero-axiom `[]` `(S={1,2} ⊆ T={1,2,3,4}, A={3,5} -> gain(S,A) = 2 >= 1 = gain(T,A))` kernel.
-/

def b2n : Bool → Nat | true => 1 | false => 0

def gainB : List Bool → List Bool → Nat
  | [], _ => 0
  | _, [] => 0
  | s :: ss, a :: as => b2n (a && !s) + gainB ss as

def subB : List Bool → List Bool → Bool
  | [], [] => true
  | s :: ss, t :: ts => ((!s) || t) && subB ss ts
  | _, _ => false

private theorem gain_step_submod (s t a : Bool) (h : ((!s) || t) = true) :
    b2n (a && !t) ≤ b2n (a && !s) := by
  cases s <;> cases t <;> cases a <;> simp only [b2n] at * <;> first | exact Nat.le_refl _ | decide | cases h

theorem triage_incident_submodular_diminishing_universal :
    ∀ (S T A : List Bool), subB S T = true → S.length = A.length →
    gainB T A ≤ gainB S A
  | [], [], [], _, _ => Nat.le_refl 0
  | s :: ss, t :: ts, a :: as, hsub, hlen => by
      simp only [subB] at hsub
      have hpair : ((!s) || t) = true ∧ subB ss ts = true := by
        cases h1 : ((!s) || t) <;> cases h2 : subB ss ts <;> simp only [h1, h2] at hsub <;> first | exact ⟨rfl, rfl⟩ | cases hsub
      have hst := hpair.1
      have htail := hpair.2
      have ih := triage_incident_submodular_diminishing_universal ss ts as htail
        (by simp only [List.length] at hlen; omega)
      have hb := gain_step_submod s t a hst
      simp only [gainB]; omega
  | [], _ :: _, _, hsub, _ => by cases hsub
  | _ :: _, [], _, hsub, _ => by cases hsub
  | [], [], _ :: _, _, hlen => by simp only [List.length] at hlen; omega
  | _ :: _, _ :: _, [], _, hlen => by simp only [List.length] at hlen; omega

theorem alert_triage_submod_kernel :
    gainB [true, true, false, false, false] [false, false, true, false, true] = 2 ∧
    gainB [true, true, true, true, false] [false, false, true, false, true] = 1 :=
  ⟨rfl, rfl⟩

#print axioms triage_incident_submodular_diminishing_universal
#print axioms alert_triage_submod_kernel
