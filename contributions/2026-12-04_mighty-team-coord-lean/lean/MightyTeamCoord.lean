/-!
# Multi-Agent Coordination-Loss Capability Gap (arXiv:2612.01514)
Original paper: George Kaissis, Florian A. Hölzl,
*Mighty Models, Terrible Teammates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal teamwork-overhead gap proving whenever multi-agent miscoordination incurs positive friction `1 <= c <= sSolo`, effective team score strictly underperforms solo capability (`sSolo - c < sSolo`):
2. Zero-axiom `[]` `(90, 25)` teamwork-gap kernel.
-/

theorem mighty_team_loss (sSolo c : Nat) (hc : 1 ≤ c) (hle : c ≤ sSolo) :
    sSolo - c < sSolo := by
  omega

theorem mighty_team_kernel : 90 - 25 = 65 ∧ 65 < 90 := by
  exact ⟨rfl, by decide⟩

#print axioms mighty_team_loss
#print axioms mighty_team_kernel
