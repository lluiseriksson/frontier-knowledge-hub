# Handle-Disk Wormhole in JT Gravity: Constructive Lean 4 Universal Surface-Gluing Euler Additivity, V_{1,1} Positivity/Dilaton Zero & Zero-Axiom [] Do-Norbury Kernel

- **Original Paper:** Douglas Stanford & Zhenbin Yang, [arXiv:2612.04224](https://arxiv.org/abs/2612.04224)
- **Date (UTC):** 2026-12-03T08:16:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4760603c4b68fb60`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_handle_disk_wormhole_jt.py`](src/verify_handle_disk_wormhole_jt.py), [`lean/HandleDiskWormholeJT.lean`](lean/HandleDiskWormholeJT.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Douglas Stanford and Zhenbin Yang ([arXiv:2612.04224](https://arxiv.org/abs/2612.04224), *More on the handle-disk wormhole*) analyze the genus-one single-boundary handle-disk wormhole (`g=1, n=1`) and its underlying classical solution in JT gravity and beyond.

## Our Verified Contribution

1. **Universal Hyperbolic Surface-Gluing Euler Additivity, Universal `V_{1,1}(b)` Positivity & Dilaton Zero + Zero-Axiom `[]` Do-Norbury `V_{1,2} -> V_{1,1}` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that separating and non-separating boundary gluings preserve `chi_{g,n} = 2 - 2g - n` (so self-gluing pair of pants `(0,3)` gives handle-disk `(1,1)` with `chi=-1`), proves `48*V_{1,1} = b^2 + 4*u > 0` for `u > 0` with exact dilaton zero at `b^2 = -4*u`, and certifies `V_{1,2} -> V_{1,1}` Do-Norbury reduction with zero axioms.
2. **Exact Mirzakhani `V_{1,1}, V_{0,4}, V_{1,2}` Polynomial & Do-Norbury Dilaton Audit (Python `0/0/0`):** verifies exact rational Weil-Petersson volume polynomials, `V_{1,1}(0) = pi^2/12`, `V_{1,2}(0,0) = pi^4/8`, and exact Do-Norbury identity.
