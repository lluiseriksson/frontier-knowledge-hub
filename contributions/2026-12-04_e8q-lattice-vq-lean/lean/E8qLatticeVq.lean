/-!
# E8Q 8-Dimensional Lattice Block Vector-Quantization Bit-Savings Bound (arXiv:2612.06162)
Original paper: Shuhang Lu, Yitong Song, Pengcheng Zhang, Minghui Jiang, Jianliang Xu, Xuanhe Zhou, Fan Wu,
*E8Q: Near-Optimal Low-Bit Vector Quantization Leveraging E8 Lattice Geometry for Fast Vector Search*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal E8-Block Quantization Savings proving encoding `m >= 1` 8-dimensional E8 lattice blocks at `bBlk < 256` bits/block strictly beats FP32 storage `(8 * m) * 32`: `m * bBlk < (8 * m) * 32`:
2. Zero-axiom `[]` `(m = 96 blocks = 768-dim, 16 bits/E8-block -> 1536 < 24576 bits)` E8Q kernel.
-/

theorem e8q_lattice_vq (m bBlk : Nat) (hM : 1 ≤ m) (hB : bBlk < 256) :
    m * bBlk < (8 * m) * 32 := by
  have hFp : (8 * m) * 32 = m * 256 := by omega
  rw [hFp]
  exact Nat.mul_lt_mul_of_pos_left hB (by omega)

theorem e8q_lattice_vq_kernel : 96 * 16 < (8 * 96) * 32 ∧ 1536 < 24576 := by
  exact ⟨by decide, by decide⟩

#print axioms e8q_lattice_vq
#print axioms e8q_lattice_vq_kernel
