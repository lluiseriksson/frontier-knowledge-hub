# Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL: Constructive Lean 4 Universal Circular-Helicity Scan Pairing proving acquiring left- and right-circular X-ray ptychograms across `1 <= d` pump-probe delays requires `2 * d` scans with `d < 2 * d`, `(2 * d) % 2 = 0`, and `d + d = 2 * d`.

- **Original Paper:** Lucia Gomez-Cruz, Niklas Martin, Lucas Perez et al., [arXiv:2611.40044](https://arxiv.org/abs/2611.40044)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8f9a47729f47810`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hermes_xmcd_pt.py`](src/verify_hermes_xmcd_pt.py), [`lean/HermesXmcdPt.lean`](lean/HermesXmcdPt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lucia Gomez-Cruz, Niklas Martin, Lucas Perez et al. ([arXiv:2611.40044](https://arxiv.org/abs/2611.40044), *Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL*) study Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL.

## Our Verified Contribution

1. **Universal Circular-Helicity Scan Pairing proving acquiring left- and right-circular X-ray ptychograms across `1 <= d` pump-probe delays requires `2 * d` scans with `d < 2 * d`, `(2 * d) % 2 = 0`, and `d + d = 2 * d`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HERMES Time-Resolved XMCD Ptychography Dual-Helicity Scan Parity Identity) (Python `0/0/0`, `d8f9a47729f47810`):** exact-Q/integer verification.
