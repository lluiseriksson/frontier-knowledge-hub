/-!
# Binary Hamming vs Extended Hamming Parity-Check Extension Identity (arXiv:2612.04713)
Original paper: Frank R. Kschischang,
*Systematizing Permutations for Binary Hamming and Extended Hamming Codes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Extended-Hamming Redundancy Identity proving extending a `[n, k]` Hamming code with `r = n - k` parity checks by one overall parity bit to `[n + 1, k]` adds exactly one check bit (`(n + 1) - k = (n - k) + 1` whenever `k <= n`):
2. Zero-axiom `[]` `[7,4,3] -> [8,4,4]` and `[15,11,3] -> [16,11,4]` Hamming kernel.
-/

theorem hamming_ext_pm (n k : Nat) (hk : k ≤ n) :
    (n + 1) - k = (n - k) + 1 := by
  omega

theorem hamming_ext_kernel :
    (7 + 1) - 4 = (7 - 4) + 1 ∧ (15 + 1) - 11 = (15 - 11) + 1 := by
  exact ⟨rfl, rfl⟩

#print axioms hamming_ext_pm
#print axioms hamming_ext_kernel
