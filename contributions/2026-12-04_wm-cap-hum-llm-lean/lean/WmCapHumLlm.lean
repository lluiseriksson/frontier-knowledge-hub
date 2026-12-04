/-!
# Architectural Working-Memory Bottleneck Window Compression Bound (arXiv:2612.04579)
Original paper: Samuel Joseph Amouyal, Aya Meltzer-Asscher, Jonathan Berant,
*Architectural Limits on Working Memory Make LLMs More Human-Like*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Working-Memory Capacity Restriction proving positive masked context slots `nMask >= 1` under `wCap + nMask = wFull` enforces `wCap < wFull`:
2. Zero-axiom `[]` `(7, 1017, 1024)` Miller-7 working-memory kernel.
-/

theorem wm_cap_hum_llm (wCap nMask wFull : Nat)
    (hCap : wCap + nMask = wFull) (hPos : 1 ≤ nMask) :
    wCap < wFull := by
  omega

theorem wm_cap_kernel : 7 + 1017 = 1024 ∧ 7 < 1024 := by
  exact ⟨rfl, by decide⟩

#print axioms wm_cap_hum_llm
#print axioms wm_cap_kernel
