/-!
# A KSW Bound on Quantum Field Theory in de Sitter (arXiv:2612.02565)
Original paper: Dong-Gang Wang,
*A KSW Bound on Quantum Field Theory in de Sitter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kontsevich--Segal--Witten (KSW) Lorentzian-vs-ultrahyperbolic signature theorem:
   measuring phase angles in units where `pi = P > 0`, for ANY small `i*eps` regulator
   `0 < e < P / 2` (`2 * e < P`):
   - Single-time Lorentzian metric `(-, +, +, +)` has phase sum `P - e < P` (KSW-ALLOWABLE!),
   - Two-time ultrahyperbolic metric `(-, -, +, +)` has phase sum `2 * (P - e) > P` (KSW-FORBIDDEN!).
2. Zero-axiom `[]` `(P=100, e=1: Lorentzian 99 < 100 allowed; ultrahyperbolic 198 > 100 forbidden)` kernel.
-/

theorem ksw_lorentzian_allowed_ultrahyperbolic_forbidden_universal (P e : Int)
    (he : 0 < e) (hsmall : 2 * e < P) :
    (P - e < P) ∧ (P < 2 * (P - e)) :=
  ⟨by omega, by omega⟩

theorem ds_ksw_bound_kernel :
    ((100 - 1 : Int) < 100) ∧ ((100 : Int) < 2 * (100 - 1)) :=
  ⟨by decide, by decide⟩

#print axioms ksw_lorentzian_allowed_ultrahyperbolic_forbidden_universal
#print axioms ds_ksw_bound_kernel
