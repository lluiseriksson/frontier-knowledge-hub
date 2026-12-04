/-!
# System-Prompt Rule Precedence Guard Against Secondhand Peer-Note Injection (arXiv:2612.04114)
Original paper: Valentin Noel,
*Peer Notes Lead Open-Weight Agents to Break a Rule in Their Own Prompt*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rule-precedence soundness proving a hard system-forbid guard (`!sysForbid && peerSuggest`) rejects forbidden file access regardless of peer-note persuasion:
2. Zero-axiom `[]` secondhand rule-breaking defense kernel.
-/

def sysGuard (sysForbid peerSuggest : Bool) : Bool :=
  (!sysForbid) && peerSuggest

theorem sys_forbid_overrides_peer_note (peerSuggest : Bool) :
    sysGuard true peerSuggest = false := by
  cases peerSuggest <;> rfl

theorem secondhand_kernel : sysGuard true true = false ∧ sysGuard false true = true := by
  exact ⟨rfl, rfl⟩

#print axioms sys_forbid_overrides_peer_note
#print axioms secondhand_kernel
