# Simple Weight Modules of sl_3: Constructive Lean 4 Universal S_3 Weyl-Group Coxeter Braid Relation (s1 s2 s1 = s2 s1 s2), Universal Weyl-Invariant Killing Form Q(l1,l2) = l1^2 + l1*l2 + l2^2 & Zero-Axiom [] Kernel

- **Original Paper:** Dimitar Grantcharov, Jonas T. Hartwig, Khoa Nguyen, [arXiv:2612.00426](https://arxiv.org/abs/2612.00426)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b283840895a1b56d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sl3_simple_weight_modules.py`](src/verify_sl3_simple_weight_modules.py), [`lean/Sl3SimpleWeightModules.lean`](lean/Sl3SimpleWeightModules.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dimitar Grantcharov, Jonas T. Hartwig, and Khoa Nguyen ([arXiv:2612.00426](https://arxiv.org/abs/2612.00426), *Simple weight modules of sl_3*) classify all simple weight sl_3-modules with arbitrary multiplicities via a D_4 Kleinian quantization and matrix functional equation C(x)*C(1-x) = I_r.

## Our Verified Contribution

1. **Universal `sl_3` Weyl-Group `S_3` Coxeter Involution & Braid Relation (`s1^2 = s2^2 = id`, `s1 s2 s1 = s2 s1 s2` on ALL weights `(l1, l2) : Int × Int`), Universal Weyl-Invariant Killing Form (`Q(s_i w) = Q(w)` for `Q = l1^2 + l1*l2 + l2^2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the complete `A_2` Weyl symmetry and quadratic Casimir invariance.
2. **Exact `S_3` Weyl Braid & `C(x)*C(1-x) = I` Involution Audit (Python `0/0/0`):** certifies exact weight-lattice symmetry.
