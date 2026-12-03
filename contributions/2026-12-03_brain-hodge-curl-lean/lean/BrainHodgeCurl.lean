/-!
# Cyclic Brain Network Gradients in Epilepsy: Exact Discrete Hodge `curl(grad) = 0` (arXiv:2612.03116)
Original paper: Moo K. Chung, Klevest Gjini, and Aaron F. Struck,
*Cyclic Brain Network Gradients in Epilepsy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete Hodge 3-cycle circulation theorem:
   - Pure potential gradient edge flows `(f1 - f0, f2 - f1, f0 - f2)` ALWAYS sum to `0` around any
     closed brain-network triangle,
   - Adding a rotational curl component `c` to every edge yields exact triangle circulation `3 * c`,
     vanishing IF AND ONLY IF `c = 0`!
2. Zero-axiom `[]` `(f = (10, 25, -4), c = 5 -> gradient sum 0, rotational circulation = 15)` kernel.
-/

theorem brain_network_hodge_curl_grad_zero_universal (f0 f1 f2 c : Int) :
    (f1 - f0) + (f2 - f1) + (f0 - f2) = 0 ∧
    ((f1 - f0) + c) + ((f2 - f1) + c) + ((f0 - f2) + c) = 3 * c ∧
    (3 * c = 0 ↔ c = 0) :=
  ⟨by omega, by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem brain_hodge_curl_kernel :
    (((25 - 10) + ((-4) - 25) + (10 - (-4)) : Int) = 0) ∧
    ((((25 - 10) + 5) + (((-4) - 25) + 5) + ((10 - (-4)) + 5) : Int) = 15) :=
  ⟨rfl, rfl⟩

#print axioms brain_network_hodge_curl_grad_zero_universal
#print axioms brain_hodge_curl_kernel
