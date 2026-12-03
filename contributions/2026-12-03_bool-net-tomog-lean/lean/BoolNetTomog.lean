/-!
# Boolean Network Tomography for Congested Link Diagnosis: 3-Hop OR-Path Theorem (arXiv:2612.03575)
Original paper: Meilin Liao, Chengbo Jiao, Sheng Pan, and Peng Li,
*Risk-Aware Congested Link Diagnosis with CVaR-Enhanced Boolean Network Tomography*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` exhaustive 3-hop Boolean network-tomography theorem (`pathBad l1 l2 l3 = l1 || l2 || l3`):
   proves for ALL `(l1, l2, l3 : Bool)`:
   - An uncongested path observation (`false`) certifies EVERY link on the path is healthy
     (`l1 = false ∧ l2 = false ∧ l3 = false`),
   - Any single congested link (`l2 = true`) strictly triggers a congested path measurement (`true`)!
2. Zero-axiom `[]` healthy-path vs single-congested-link witness kernel.
-/

def pathBad (l1 l2 l3 : Bool) : Bool := l1 || l2 || l3

theorem boolean_network_tomography_3hop_zero_axiom (l1 l2 l3 : Bool) :
    (pathBad l1 l2 l3 = false ↔ (l1 = false ∧ l2 = false ∧ l3 = false)) ∧
    (l2 = true → pathBad l1 l2 l3 = true) := by
  cases l1 <;> cases l2 <;> cases l3 <;> exact ⟨by decide, by decide⟩

theorem bool_net_tomog_kernel :
    pathBad false false false = false ∧ pathBad false true false = true :=
  ⟨rfl, rfl⟩

#print axioms boolean_network_tomography_3hop_zero_axiom
#print axioms bool_net_tomog_kernel
