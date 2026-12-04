/-!
# PRProducer Multi-Scene Video Storyboard Duration Conservation (arXiv:2612.05608)
Original paper: Tingshu Mou, Jiayu Li, Xincheng Shuai, Wei Cheng, Yixiao Fang, Xianfang Zeng, Yuchen Zhang, Yiying Yang, Tiehua Zhang, Gang Yu, Xingjun Ma,
*PRProducer: Automated Video Creation with a Human-Like Creative Workflow*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Storyboard Duration-Trim Identity proving trimming `delta >= 1` frames (`delta <= s2`) from an interior scene strictly shortens total cut length `s1 + (s2 - delta) + s3 < s1 + s2 + s3` by exact `delta`:
2. Zero-axiom `[]` `(10 + (25 - 5) + 15 = 45 < 50)` storyboard kernel.
-/

theorem prproducer_vid (s1 s2 s3 delta : Nat) (hPos : 1 ≤ delta) (hLe : delta ≤ s2) :
    s1 + (s2 - delta) + s3 < s1 + s2 + s3 ∧
    (s1 + (s2 - delta) + s3) + delta = s1 + s2 + s3 := by
  exact ⟨by omega, by omega⟩

theorem prproducer_vid_kernel :
    10 + (25 - 5) + 15 < 10 + 25 + 15 ∧ (10 + (25 - 5) + 15) + 5 = 10 + 25 + 15 := by
  exact ⟨by decide, rfl⟩

#print axioms prproducer_vid
#print axioms prproducer_vid_kernel
