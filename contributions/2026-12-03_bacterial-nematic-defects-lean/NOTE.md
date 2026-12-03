# Deformable Bacterial Colonies & Persistent Homology: Constructive Lean 4 Universal Nematic (+1/2, -1/2) Defect Pair-Creation Topological Charge Conservation, Betti-0 Fragmentation Euler Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Hiroshi Horii, Anupam Sengupta, [arXiv:2612.03157](https://arxiv.org/abs/2612.03157)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5eaf9c8e6c719592`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bacterial_nematic_defects.py`](src/verify_bacterial_nematic_defects.py), [`lean/BacterialNematicDefects.lean`](lean/BacterialNematicDefects.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiroshi Horii and Anupam Sengupta ([arXiv:2612.03157](https://arxiv.org/abs/2612.03157), *Bacterial colonies with deformable cells: Order, defects, and persistent homology*) show cell compliance drives +1/2 and -1/2 defect proliferation and higher Betti-0 network fragmentation in growing biofilms.

## Our Verified Contribution

1. **Universal Nematic `(+1/2, -1/2)` Defect Pair-Creation Charge Conservation (`(np + k) - (nm + k) = np - nm` while total count rises by `2*k`), Universal Betti-0 Fragmentation Monotonicity & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact topological charge invariance under pair proliferation.
2. **Exact-Q 3-Event Pair-Creation Charge Conservation Audit (Python `0/0/0`):** certifies exact invariant charge `Q = 1`.
