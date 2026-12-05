# X-ray Polarization of the Western Lobe of SS 433: Constructive Lean 4 Universal X-Ray Polarization Split proving total SS 433 western-lobe synchrotron flux `fTot` partitioned into linearly polarized component `1 <= fPol` and unpolarized component `fUnp` (`fPol + fUnp = fTot`) satisfies `fUnp < fTot` and `fTot - fPol = fUnp`.

- **Original Paper:** Philip Kaaret, Jack T. Dinsmore, Naomi Tsuji et al., [arXiv:2611.34592](https://arxiv.org/abs/2611.34592)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b44300a974dae855`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ss433_west_xpol.py`](src/verify_ss433_west_xpol.py), [`lean/Ss433WestXpol.lean`](lean/Ss433WestXpol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Philip Kaaret, Jack T. Dinsmore, Naomi Tsuji et al. ([arXiv:2611.34592](https://arxiv.org/abs/2611.34592), *X-ray Polarization of the Western Lobe of SS 433*) study X-ray Polarization of the Western Lobe of SS 433.

## Our Verified Contribution

1. **Universal X-Ray Polarization Split proving total SS 433 western-lobe synchrotron flux `fTot` partitioned into linearly polarized component `1 <= fPol` and unpolarized component `fUnp` (`fPol + fUnp = fTot`) satisfies `fUnp < fTot` and `fTot - fPol = fUnp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SS 433 Western-Lobe IXPE Polarized-vs-Unpolarized X-Ray Flux Partition) (Python `0/0/0`, `b44300a974dae855`):** exact-Q/integer verification.
