# Offline to Online: Real time Speed and Traversability adaptation for Global Costmaps: Constructive Lean 4 Universal Conservative Speed-Adaptation Bound proving taking the conservative minimum `Nat.min vOff vOn` of offline prior speed `vOff <= vMax` and online traversability speed `vOn` guarantees `Nat.min vOff vOn <= vOff ∧ Nat.min vOff vOn <= vOn ∧ Nat.min vOff vOn <= vMax`

- **Original Paper:** Kasi Viswanath, Jason M. Gregory, Srikanth Saripalli, [arXiv:2612.04979](https://arxiv.org/abs/2612.04979)
- **Date (UTC):** 2026-12-04T18:59:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f6b3f458dd86c312`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_costmap_trav_adp.py`](src/verify_costmap_trav_adp.py), [`lean/CostmapTravAdp.lean`](lean/CostmapTravAdp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kasi Viswanath, Jason M. Gregory, Srikanth Saripalli ([arXiv:2612.04979](https://arxiv.org/abs/2612.04979), *Offline to Online: Real time Speed and Traversability adaptation for Global Costmaps*) study Offline to Online: Real time Speed and Traversability adaptation for Global Costmaps.

## Our Verified Contribution

1. **Universal Conservative Speed-Adaptation Bound proving taking the conservative minimum `Nat.min vOff vOn` of offline prior speed `vOff <= vMax` and online traversability speed `vOn` guarantees `Nat.min vOff vOn <= vOff ∧ Nat.min vOff vOn <= vOn ∧ Nat.min vOff vOn <= vMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Offline-to-Online Global Costmap Traversability Speed-Safety Bound) (Python `0/0/0`, `f6b3f458dd86c312`):** exact-Q/integer verification.
