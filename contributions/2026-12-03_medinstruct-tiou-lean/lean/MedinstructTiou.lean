/-!
# MedInstructBench Procedural Step Temporal-IoU Unit Enclosure (arXiv:2612.03656)
Original paper: Zihao Chen, Frederic Li, Falco Lentzsch, Miho Ohsaki, Marcin Grzegorzek, Kimiaki Shirahama,
*MedInstructBench: Vision-Audio-Language Benchmark Towards Procedural Step Segmentation and Captioning in Medical Instructional Videos*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-IoU bound proving `inter <= lp + lg - inter` whenever `inter <= lp` and `inter <= lg`, with exact equality `tIoU = 1` IFF `lp = inter ∧ lg = inter`:
2. Zero-axiom `[]` procedural-video tIoU kernel.
-/

theorem medinstruct_tiou_le_one (inter lp lg : Nat) (h1 : inter ≤ lp) (h2 : inter ≤ lg) :
    inter ≤ lp + lg - inter ∧ (inter = lp + lg - inter ↔ (lp = inter ∧ lg = inter)) := by
  constructor
  · omega
  · constructor
    · intro h; exact ⟨by omega, by omega⟩
    · intro ⟨a, b⟩; omega

theorem medinstruct_kernel : 18 ≤ 24 + 30 - 18 ∧ 18 + 18 = 24 + 30 - 18 := by
  exact ⟨by decide, rfl⟩

#print axioms medinstruct_tiou_le_one
#print axioms medinstruct_kernel
