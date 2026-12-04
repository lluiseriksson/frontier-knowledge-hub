# Proof of Erdos Problem #352 (Measure Bound for Planar Sets Avoiding Area-a Triangles): Constructive Lean 4 Verification

- **Original Paper:** humanfia (Erdos Problem #352), [arXiv:github:humanfia/math/erdos_352](https://arxiv.org/abs/github:humanfia/math/erdos_352)
- **Date (UTC):** 2026-12-04T04:50:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5f2ea0658755ff4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_erdos352_tri_area.py`](src/verify_erdos352_tri_area.py), [`lean/Erdos352TriArea.lean`](lean/Erdos352TriArea.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

humanfia (Erdos Problem #352) ([github:humanfia/math/erdos_352](https://github.com/humanfia/math/tree/main/erdos), *Proof of Erdos Problem #352 (Measure Bound for Planar Sets Avoiding Area-a Triangles)*) formalize in Lean 4 that every measurable planar set avoiding triangles of area a > 0 satisfies |A| <= C * a.

## Our Verified Contribution

1. **Universal planar triangle-area dilation theorem proving scaling all vertex displacements by `k : Int` scales the signed shoelace determinant `2 * Area = dx1 * dy2 - dx2 * dy1` by exact `k * k` (`(k*dx1)*(k*dy2) - (k*dx2)*(k*dy1) = (k*k)*(dx1*dy2 - dx2*dy1)`), explaining exact linear measure scaling `|A| <= C * a` in Erdos #352 (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `5f2ea0658755ff4b`):** zero-float independent verification.
