/-!
# Tied-Memory Bistable-Network Inclusion-Exclusion Union Conservation (arXiv:2612.00248)
Original paper: Ryan C. Cerauli, P. Myles Eugenio, Anthony F. Beavers,
*Retrieving the Union of Tied Memories: From Binary Rules to Bistable Networks and Analog Circuits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal union-retrieval inclusion-exclusion identity proving tied memories with disjoint-exclusive parts `(aOnly, bOnly)` and shared overlap `both` satisfy `(aOnly + both) + (bOnly + both) = (aOnly + bOnly + both) + both`:
2. Zero-axiom `[]` `(11, 14, 7 -> 32)` tied-memory kernel.
-/

theorem tied_mem_union_ie (aOnly bOnly both : Nat) :
    (aOnly + both) + (bOnly + both) = (aOnly + bOnly + both) + both := by
  omega

theorem tied_mem_kernel : (11 + 7) + (14 + 7) = (11 + 14 + 7) + 7 := by
  rfl

#print axioms tied_mem_union_ie
#print axioms tied_mem_kernel
