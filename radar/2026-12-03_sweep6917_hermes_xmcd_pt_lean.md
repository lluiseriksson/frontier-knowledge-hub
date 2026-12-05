# Sweep #6917 — Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL: Constructive Lean 4 Universal Circular-Helicity Scan Pairing proving acquiring left- and right-circular X-ray ptychograms across `1 <= d` pump-probe delays requires `2 * d` scans with `d < 2 * d`, `(2 * d) % 2 = 0`, and `d + d = 2 * d`. (`arXiv:2611.40044`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Lucia Gomez-Cruz, Niklas Martin, Lucas Perez et al. ([arXiv:2611.40044](https://arxiv.org/abs/2611.40044))
- **Contribution:** `contributions/2026-12-04_hermes-xmcd-pt-lean` (#6656)
- **Verification:** Python `0/0/0` (`d8f9a47729f47810`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Circular-Helicity Scan Pairing proving acquiring left- and right-circular X-ray ptychograms across `1 <= d` pump-probe delays requires `2 * d` scans with `d < 2 * d`, `(2 * d) % 2 = 0`, and `d + d = 2 * d`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HERMES Time-Resolved XMCD Ptychography Dual-Helicity Scan Parity Identity) (`0/0/0`):** exact arithmetic audit (`d8f9a47729f47810`).
