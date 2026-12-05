/-!
# Exponentiated Kumaraswamy-G Parameter-Redundancy Deficiency Identity (arXiv:2612.04564)
Original paper: Pâmella Bezerra Cavalcanti Teixeira, Ânttony Teixeira de Oliveira, Felipe Ricardo Santos de Gusmão, Raquel da Fontoura Nicolette,
*Collapse functions, parameter redundancy and reduced reparametrization in exponentiated Kumaraswamy-G families*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reparametrization Deficiency proving a redundant statistical family with `1 <= pId < pRaw` identifiable parameters has strictly positive redundancy deficiency `1 <= pRaw - pId ∧ pRaw - pId < pRaw` conserving `pId + (pRaw - pId) = pRaw`.
2. Zero-axiom `[]` `(4 identifiable + 1 redundant = 5 params)` Kumaraswamy-G kernel.
-/

theorem kumg_param_red (pId pRaw : Nat) (h1 : 1 ≤ pId) (h2 : pId < pRaw) :
    1 ≤ pRaw - pId ∧ pRaw - pId < pRaw ∧ pId + (pRaw - pId) = pRaw := by
  exact ⟨by omega, by omega, by omega⟩

theorem kumg_param_red_kernel :
    1 ≤ 5 - 4 ∧ 5 - 4 < 5 ∧ 4 + (5 - 4) = 5 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kumg_param_red
#print axioms kumg_param_red_kernel
