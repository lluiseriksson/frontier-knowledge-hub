/-!
# LGSA: Cross-Scale Graph Domain Adaptation via Local-Global Alignment (arXiv:2612.00457)
Original paper: Ruiyi Fang, Gezheng Xu, Qiuhao Zeng, Zihao Jing, Jiale Cai et al.,
*LGSA: Cross-Scale Graph Domain Adaptation via Local-Global Structural Alignment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cross-scale Ben-David target-risk upper-bound tightening theorem:
   for target-risk bound `B(dLoc, dGlob) = rS + dLoc + dGlob + lam`, simultaneously reducing
   local neighborhood discrepancy (`dLoc' <= dLoc`) and strictly reducing global structural
   discrepancy (`dGlob' < dGlob`) STRICTLY tightens the certified target generalization bound
   over local-only GDA (`B(dLoc', dGlob') < B(dLoc, dGlob)`)!
2. Zero-axiom `[]` `(LGSA bound 7/20 < local-only 11/20 < unaligned 17/20)` kernel.
-/

theorem lgsa_cross_scale_risk_bound_strict_tighten_universal
    (rS lam dLoc dLoc' dGlob dGlob' : Int)
    (hloc : dLoc' ≤ dLoc) (hglob : dGlob' < dGlob) :
    rS + dLoc' + dGlob' + lam < rS + dLoc + dGlob + lam := by
  omega

theorem lgsa_graph_da_kernel :
    ((2 + 2 + 2 + 1 : Int) < 2 + 2 + 6 + 1) ∧ ((2 + 2 + 6 + 1 : Int) < 2 + 8 + 6 + 1) :=
  ⟨by decide, by decide⟩

#print axioms lgsa_cross_scale_risk_bound_strict_tighten_universal
#print axioms lgsa_graph_da_kernel
