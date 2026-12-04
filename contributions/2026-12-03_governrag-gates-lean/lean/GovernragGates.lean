/-!
# GovernRAG Conjunctive 4-Gate Zero-Leak Governance Soundness (arXiv:2612.02208)
Original paper: Madhav Sunil, Tasneem AS,
*GovernRAG: Governance of Retrieval and Response Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-gate conjunctive soundness proving emission requires all four gates (access, version, grounding, confidence) and any single failed gate forces abstention:
2. Zero-axiom `[]` exhaustive 4-gate soundness kernel.
-/

def governAllow (acc ver grd conf : Bool) : Bool :=
  acc && ver && grd && conf

theorem governrag_zero_leak_soundness (acc ver grd conf : Bool)
    (h : governAllow acc ver grd conf = true) :
    acc = true ∧ ver = true ∧ grd = true ∧ conf = true := by
  cases acc <;> cases ver <;> cases grd <;> cases conf <;> simp [governAllow] at h ⊢

theorem governrag_any_fail_abstains (acc ver grd conf : Bool)
    (h : acc = false ∨ ver = false ∨ grd = false ∨ conf = false) :
    governAllow acc ver grd conf = false := by
  cases acc <;> cases ver <;> cases grd <;> cases conf <;> simp [governAllow] at h ⊢

theorem governrag_kernel :
    governAllow true true true true = true ∧ governAllow true true false true = false := by
  exact ⟨rfl, rfl⟩

#print axioms governrag_zero_leak_soundness
#print axioms governrag_any_fail_abstains
#print axioms governrag_kernel
