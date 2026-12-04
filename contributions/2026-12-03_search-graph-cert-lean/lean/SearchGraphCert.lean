/-
Wave RR Item 1 — arXiv:2612.02877 [q-bio.QM]
Original paper: Aurelien Pelissier,
  "Certify the decision, not the outcome: Bayesian experimental design on search graphs"
Our constructive formalization: decision certification from L(a*) >= U(a) + delta
independently of continuation interval width U(a*) - L(a*), plus exact DAG transposition
deduplication savings (k - 1) * s.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem decision_cert_without_outcome_cert
    (lStar vStar uStar lAlt vAlt uAlt delta : Int)
    (hStar : lStar ≤ vStar ∧ vStar ≤ uStar)
    (hAlt : lAlt ≤ vAlt ∧ vAlt ≤ uAlt)
    (hSep : uAlt + delta ≤ lStar) :
    vAlt + delta ≤ vStar := by
  omega

theorem dag_transposition_savings (k s : Nat) (hk : 1 ≤ k) :
    k * s = s + (k - 1) * s := by
  have h1 : k = 1 + (k - 1) := by omega
  conv => lhs; rw [h1]
  rw [Nat.add_mul, Nat.one_mul]

theorem cert_gap_monotone (l1 l2 u1 u2 : Int) (hl : l1 ≤ l2) (hu : u2 ≤ u1) :
    l1 - u1 ≤ l2 - u2 := by
  omega

#print axioms decision_cert_without_outcome_cert
#print axioms dag_transposition_savings
#print axioms cert_gap_monotone

theorem search_graph_cert_kernel : (55 + 5 : Int) ≤ 60 ∧ 12 * 50 = 50 + 11 * 50 := ⟨by decide, rfl⟩
#print axioms search_graph_cert_kernel
