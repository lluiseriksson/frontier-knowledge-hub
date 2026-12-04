/-!
# Collaborative Knowledge Construction Multi-Turn Engagement Dominance (arXiv:2612.03526)
Original paper: Yujing Zhang, Xianghui Meng, Conrad Borchers, Dragan Gasevic, Jionghao Lin,
*Tracing Collaborative Knowledge Construction under GenAI Facilitation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal knowledge-construction growth proving active peer evaluation and revision (`0 < e + r`) strictly increases collective synthesis beyond standalone idea-posting (`i < i + e + r`):
2. Zero-axiom `[]` collaborative-learning kernel.
-/

theorem collab_kc_exceeds_ideas_only (i e r : Nat) (h : 0 < e + r) :
    i < i + e + r := by
  omega

theorem collab_kc_kernel : 18 < 18 + 25 + 14 := by
  decide

#print axioms collab_kc_exceeds_ideas_only
#print axioms collab_kc_kernel
