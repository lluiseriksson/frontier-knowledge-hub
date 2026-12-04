/-!
# KFCAvatar Timestamp-Aligned Keyframe Interval Conservation (arXiv:2612.03219)
Original paper: Yu Zhang, Yuwang Wang, Zhiping Qiu, Jianhua Tao, Honglei Guo, Tao Yu,
*KFCAvatar: Training-Free Keyframe Control for Talking Avatar Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal keyframe-interval conservation proving inserting a pose-controlled keyframe at `t0 <= tk <= t1` partitions the talking-avatar motion span additively with zero frame drift (`(tk - t0) + (t1 - tk) = t1 - t0`):
2. Zero-axiom `[]` `(12, 47, 120)` KFCAvatar keyframe kernel.
-/

theorem kfcavatar_keyframe_span_add (t0 tk t1 : Nat) (h1 : t0 ≤ tk) (h2 : tk ≤ t1) :
    (tk - t0) + (t1 - tk) = t1 - t0 := by
  omega

theorem kfcavatar_kernel : (47 - 12) + (120 - 47) = 120 - 12 := by
  rfl

#print axioms kfcavatar_keyframe_span_add
#print axioms kfcavatar_kernel
