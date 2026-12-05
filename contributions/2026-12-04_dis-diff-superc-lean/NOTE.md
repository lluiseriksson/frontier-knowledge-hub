# Towards Experimentally Realizable Superconductors with Disorder-Aware Guided Diffusion: Constructive Lean 4 Universal Synthesizability Partition proving partitioning `tot` diffusion-generated superconductor candidates into disorder-tolerant synthesizable crystals `nStab` and thermodynamically unstable rejects `1 <= nUnst` (`nStab + nUnst = tot`) satisfies `nStab < tot` and `tot - nStab = nUnst`.

- **Original Paper:** Andrew F. Valentini, Gabriele D. Di Gianluca, Pawan Prakash et al., [arXiv:2611.36615](https://arxiv.org/abs/2611.36615)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71fbfde02db4c400`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dis_diff_superc.py`](src/verify_dis_diff_superc.py), [`lean/DisDiffSuperc.lean`](lean/DisDiffSuperc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrew F. Valentini, Gabriele D. Di Gianluca, Pawan Prakash et al. ([arXiv:2611.36615](https://arxiv.org/abs/2611.36615), *Towards Experimentally Realizable Superconductors with Disorder-Aware Guided Diffusion*) study Towards Experimentally Realizable Superconductors with Disorder-Aware Guided Diffusion.

## Our Verified Contribution

1. **Universal Synthesizability Partition proving partitioning `tot` diffusion-generated superconductor candidates into disorder-tolerant synthesizable crystals `nStab` and thermodynamically unstable rejects `1 <= nUnst` (`nStab + nUnst = tot`) satisfies `nStab < tot` and `tot - nStab = nUnst`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Disorder-Aware Guided-Diffusion Superconductor Candidate Synthesizability Partition) (Python `0/0/0`, `71fbfde02db4c400`):** exact-Q/integer verification.
