/-!
# LeanHardware Intent-to-RTL Verified 1-Bit Full-Adder Specification Equivalence (arXiv:2612.05355)
Original paper: Wenji Fang, Ziyi Yang, Peichen Xie, Xian Zhang, Ruize Tang, Tianyu Chen, Fan Yang, Jing Wang, Yao Lu, Mengming Li, Wenkai Li, Zhiyuan Yan, Hongce Zhang, Zhiyao Xie,
*LeanHardware: Bringing Formal Assurance to Vibe Hardware Development from Intent to RTL via Lean 4*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gate-Level Full-Adder Correctness proving that for all Boolean RTL inputs `a b cin : Bool`, gate-level `sumBit = xor (xor a b) cin` and `coutBit = (a && b) || (cin && xor a b)` exactly satisfy arithmetic specification `b2n a + b2n b + b2n cin = 2 * b2n coutBit + b2n sumBit` (zero axioms!):
2. Zero-axiom `[]` `(a = true, b = true, cin = true -> 3 = 2*1 + 1)` RTL full-adder kernel.
-/

def b2n (x : Bool) : Nat := if x then 1 else 0

theorem leanhardware_rtl (a b cin : Bool) :
    b2n a + b2n b + b2n cin =
    2 * b2n ((a && b) || (cin && xor a b)) + b2n (xor (xor a b) cin) := by
  cases a <;> cases b <;> cases cin <;> rfl

theorem leanhardware_kernel :
    b2n true + b2n true + b2n true =
    2 * b2n ((true && true) || (true && xor true true)) + b2n (xor (xor true true) true) := by
  rfl

#print axioms leanhardware_rtl
#print axioms leanhardware_kernel
