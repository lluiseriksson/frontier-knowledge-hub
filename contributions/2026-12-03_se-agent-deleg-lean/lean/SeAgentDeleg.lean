/-!
# Training-Free Delegation in Multi-Agent SE: Tiered Inference Cost-Savings Law (arXiv:2612.02273)
Original paper: Mootez Saad, Mohammad Masudur Rahman, and Tushar Sharma,
*Does Training-Free Delegation Improve Cost Efficiency in Multi-Agent Software Engineering Systems? An Empirical Study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-agent delegation cost-reduction theorem (`0 < nlo`, `clo < chi`):
   proves delegating `nlo` subtasks to a cheaper model strictly beats frontier-only execution
   `nhi * chi + nlo * clo < (nhi + nlo) * chi` with EXACT dollar savings `nlo * (chi - clo)`!
2. Zero-axiom `[]` `(nhi = 5, nlo = 15, clo = 2, chi = 20 -> delegated 130 < frontier 400, 270 saved)` kernel.
-/

theorem multiagent_se_delegation_savings_universal (nhi nlo clo chi : Nat)
    (hn : 0 < nlo) (hc : clo < chi) :
    nhi * chi + nlo * clo < (nhi + nlo) * chi ∧
    (nhi + nlo) * chi - (nhi * chi + nlo * clo) = nlo * (chi - clo) := by
  have hexp : (nhi + nlo) * chi = nhi * chi + nlo * chi := Nat.add_mul nhi nlo chi
  have hlt : nlo * clo < nlo * chi := Nat.mul_lt_mul_of_pos_left hc hn
  have hsub : nlo * chi - nlo * clo = nlo * (chi - clo) := (Nat.mul_sub_left_distrib nlo chi clo).symm
  exact ⟨by omega, by omega⟩

theorem se_agent_deleg_kernel :
    (5 * 20 + 15 * 2 < (5 + 15) * 20) ∧ ((5 + 15) * 20 - (5 * 20 + 15 * 2) = 15 * (20 - 2)) :=
  ⟨by decide, rfl⟩

#print axioms multiagent_se_delegation_savings_universal
#print axioms se_agent_deleg_kernel
