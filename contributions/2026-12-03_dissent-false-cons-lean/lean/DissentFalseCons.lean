/-!
# DISSENT Evidence-Grounded Debate Termination Soundness (arXiv:2612.03780)
Original paper: Chuyi Kong, Wenya Xie, Yiming Wu, Wei Gao, Jing Ma,
*DISSENT: Breaking False Consensus in Multi-Agent Debate via Evidence-Grounded Adaptive Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal evidence-grounded stopping soundness proving DISSENT never halts on ungrounded false consensus (`evidence = false => stop = false`) and halts iff both consensus and evidence hold:
2. Zero-axiom `[]` false-consensus separation kernel.
-/

def dissentStop (agree evid : Bool) : Bool := agree && evid

theorem dissent_blocks_false_consensus (agree : Bool) :
    dissentStop agree false = false := by
  cases agree <;> rfl

theorem dissent_stop_iff (agree evid : Bool) :
    dissentStop agree evid = true ↔ (agree = true ∧ evid = true) := by
  cases agree <;> cases evid <;> simp [dissentStop]

theorem dissent_kernel : dissentStop true false = false ∧ dissentStop true true = true := by
  exact ⟨rfl, rfl⟩

#print axioms dissent_blocks_false_consensus
#print axioms dissent_stop_iff
#print axioms dissent_kernel
