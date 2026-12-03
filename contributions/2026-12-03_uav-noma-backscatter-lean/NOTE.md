# Secure Offloading in UAV Backscatter-NOMA Networks: Constructive Lean 4 Universal Interior NOMA Power-Allocation Non-Degeneracy & Strict SIC Decoding Order (1/2 < rho/D < 1 -> 0 < D - rho < rho) & Zero-Axiom [] Kernel

- **Original Paper:** Ngoc-Anh Bui, Anh-Nhat Nguyen, Quyet-Thang Huynh, [arXiv:2612.01861](https://arxiv.org/abs/2612.01861)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80bc1080d7445573`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_uav_noma_backscatter.py`](src/verify_uav_noma_backscatter.py), [`lean/UavNomaBackscatter.lean`](lean/UavNomaBackscatter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ngoc-Anh Bui, Anh-Nhat Nguyen, and Quyet-Thang Huynh ([arXiv:2612.01861](https://arxiv.org/abs/2612.01861), *Secure Offloading in UAV Relay-Aided IoT Networks with Backscatter Communication and NOMA*) identify interior NOMA power-allocation (rho in [0.775, 0.90]) and task-partition (alpha in [0.70, 0.90]) operating points away from degenerate boundaries.

## Our Verified Contribution

1. **Universal Interior NOMA Power-Allocation Non-Degeneracy & SIC Decoding Order (`D < 2*rho ∧ rho < D -> 0 < rho ∧ 0 < D - rho ∧ rho + (D - rho) = D ∧ D - rho < rho`) & Zero-Axiom `[]` `[0.775, 0.90]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves strict non-degeneracy and SIC ordering.
2. **Exact-Q Interior `rho` & `alpha` Operating-Band Audit (Python `0/0/0`):** checks `3/3` power and `3/3` partition points.
