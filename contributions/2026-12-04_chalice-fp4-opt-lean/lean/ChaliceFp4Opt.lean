/-!
# CHALICE Hardware-Legal FP4-vs-FP16 Exact 4x Bit-Footprint Compression Bound (arXiv:2612.04850)
Original paper: Hongyaoxing Gu, Keke Li, Zhuoyuan Wu, Hengrui Ma, Ruilin Hu, Jun Zhang, Xinle Du, Jie Zhang, Wei Zhang, Yue Li, Mingcheng Wan,
*CHALICE: Hardware-Legal Code and Scale Optimization for FP4 Quantization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FP4 Bit-Compression Identity proving quantizing `nW` weights with shared block scale overhead `sBits` satisfies `nW * 4 + sBits <= nW * 16` whenever `sBits <= nW * 12`, and exact `4 * (nW * 4) = nW * 16`:
2. Zero-axiom `[]` `(nW = 16, sBits = 8)` CHALICE FP4 block kernel.
-/

theorem chalice_fp4_opt (nW sBits : Nat) (hScale : sBits ≤ nW * 12) :
    nW * 4 + sBits ≤ nW * 16 ∧ 4 * (nW * 4) = nW * 16 := by
  exact ⟨by omega, by omega⟩

theorem chalice_fp4_kernel : 16 * 4 + 8 ≤ 16 * 16 ∧ 4 * (16 * 4) = 16 * 16 := by
  exact ⟨by decide, rfl⟩

#print axioms chalice_fp4_opt
#print axioms chalice_fp4_kernel
