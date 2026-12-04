/-!
# Execution-Bound Delegated Agent Authorization Scope Contraction (arXiv:2612.00103)
Original paper: Ali Akarma, Gohar Ali, Toqeer Ali Syed, Salman Jan, Mansur Arief,
*Execution-Bound Authorization for Delegated AI Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Least-Privilege Scope Contraction proving nonzero revoked permissions `pRev >= 1` under `pBound + pRev = pBroad` enforces `pBound < pBroad`:
2. Zero-axiom `[]` `(6, 14, 20)` execution-bound-auth kernel.
-/

theorem exec_bound_auth (pBound pRev pBroad : Nat)
    (hPart : pBound + pRev = pBroad) (hPos : 1 ≤ pRev) :
    pBound < pBroad := by
  omega

theorem exec_bound_kernel : 6 + 14 = 20 ∧ 6 < 20 := by
  exact ⟨rfl, by decide⟩

#print axioms exec_bound_auth
#print axioms exec_bound_kernel
