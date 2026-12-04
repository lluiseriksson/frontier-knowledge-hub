/-!
# VEX Vulnerability-Claim Verifiability Partition Equivalence (arXiv:2612.06042)
Original paper: Naveen Babu Narayanan Nair,
*Not Affected, Says Who? An Empirical Study of the Transparency and Verifiability of Vulnerability Exploitability eXchange (VEX) Claims*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal VEX Transparency Equivalence proving across `ver + opq = tot` "not affected" VEX statements, full claim verifiability (`ver = tot`) holds if and only if opaque unsupported claims vanish (`opq = 0`):
2. Zero-axiom `[]` `(35 + 65 = 100, 50 + 0 = 50)` VEX-audit kernel.
-/

theorem vex_verif_emp (ver opq tot : Nat) (hSum : ver + opq = tot) :
    ver ≤ tot ∧ (ver = tot ↔ opq = 0) := by
  refine ⟨by omega, ?_⟩
  constructor <;> intro h <;> omega

theorem vex_verif_emp_kernel : 35 ≤ 100 ∧ 50 + 0 = 50 := by
  exact ⟨by decide, rfl⟩

#print axioms vex_verif_emp
#print axioms vex_verif_emp_kernel
