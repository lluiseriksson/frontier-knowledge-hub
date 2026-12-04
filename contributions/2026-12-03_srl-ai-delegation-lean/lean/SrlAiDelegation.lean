/-!
# Self-Regulated Academic Writing GenAI-Delegation Trade-Off Law (arXiv:2612.02967)
Original paper: Xinyu Li, Luzhen Tang, Mengyu Xia, Zijian Li, Dragan Gasevic, Yizhou Fan,
*A Multimodal Dataset of Academic Writing Under Generative AI, Human-teacher and Rule-based Analytics Support*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fixed-session delegation trade-off proving increasing AI-delegated time (`ai1 < ai2 <= tTot`) strictly shrinks independent learner cognitive time (`tTot - ai2 < tTot - ai1`):
2. Zero-axiom `[]` 60-minute SRL writing kernel.
-/

theorem srl_delegation_reduces_self_work (ai1 ai2 tTot : Nat) (h12 : ai1 < ai2) (h2 : ai2 ≤ tTot) :
    tTot - ai2 < tTot - ai1 := by
  omega

theorem srl_kernel : 60 - 35 < 60 - 12 ∧ (60 - 35) + 35 = 60 := by
  exact ⟨by decide, rfl⟩

#print axioms srl_delegation_reduces_self_work
#print axioms srl_kernel
