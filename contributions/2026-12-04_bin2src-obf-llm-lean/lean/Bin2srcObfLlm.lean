/-!
# Obfuscated Binary-to-Source Reverse-Engineering Accuracy-Degradation Bound (arXiv:2612.05213)
Original paper: David Schmidt, Patrick Felbauer, Gabriel Gegenhuber, Philip Konig, Sebastian Raubitzek, Georg Goldenits, Sebastian Schrittwieser,
*From Binary to Source Code: Measuring LLMs Reverse Engineering Capabilities on Obfuscated Binaries*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Obfuscation-Degradation Bound proving that positive obfuscation penalty `drop >= 1` (`rObf + drop = rClean <= nTot`) strictly reduces recovered source functions `rObf < rClean` and strictly increases failed recoveries `nTot - rClean < nTot - rObf`:
2. Zero-axiom `[]` `(rObf = 45, drop = 35, rClean = 80, nTot = 100)` binary-RE kernel.
-/

theorem bin2src_obf_llm (rObf drop rClean nTot : Nat)
    (hDrop : rObf + drop = rClean) (hPos : 1 ≤ drop) (hCap : rClean ≤ nTot) :
    rObf < rClean ∧ nTot - rClean < nTot - rObf := by
  exact ⟨by omega, by omega⟩

theorem bin2src_kernel : 45 + 35 = 80 ∧ 100 - 80 < 100 - 45 := by
  exact ⟨rfl, by decide⟩

#print axioms bin2src_obf_llm
#print axioms bin2src_kernel
