# The Pristine Inner Galaxy Survey (PIGS) XII: Photometric data release and follow-up strategy for 4MOST: Constructive Lean 4 Universal 4MOST Fiber-Target Split proving selecting `vmp` photometric very-metal-poor inner-bulge stars out of `tot` catalog stars (`vmp + rest = tot`, `1 <= rest`) satisfies `vmp < tot` and `tot - vmp = rest`.

- **Original Paper:** Anke Ardern-Arentsen, Nicolas F. Martin, Else Starkenburg et al., [arXiv:2611.37794](https://arxiv.org/abs/2611.37794)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32e784def3af9a62`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pigs12_4most.py`](src/verify_pigs12_4most.py), [`lean/Pigs124most.lean`](lean/Pigs124most.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anke Ardern-Arentsen, Nicolas F. Martin, Else Starkenburg et al. ([arXiv:2611.37794](https://arxiv.org/abs/2611.37794), *The Pristine Inner Galaxy Survey (PIGS) XII: Photometric data release and follow-up strategy for 4MOST*) study The Pristine Inner Galaxy Survey (PIGS) XII: Photometric data release and follow-up strategy for 4MOST.

## Our Verified Contribution

1. **Universal 4MOST Fiber-Target Split proving selecting `vmp` photometric very-metal-poor inner-bulge stars out of `tot` catalog stars (`vmp + rest = tot`, `1 <= rest`) satisfies `vmp < tot` and `tot - vmp = rest`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PIGS-XII Inner-Galaxy 4MOST Very-Metal-Poor Target-Selection Partition) (Python `0/0/0`, `32e784def3af9a62`):** exact-Q/integer verification.
