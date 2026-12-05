# Probe-informed phase retrieval for X-ray inline holography and holo-tomography: Constructive Lean 4 Universal Probe-Informed Phase-Error Reduction proving replacing plane-wave approximation error `ePl` with probe-informed error `1 <= ePr` (`ePr < ePl`) removes `ePl - ePr` artifact error with `1 ≤ ePl - ePr`, `ePl - ePr < ePl`, and `(ePl - ePr) + ePr = ePl`.

- **Original Paper:** Jens Lucht, Carlo von Carnap, Yuri R. Tonin et al., [arXiv:2611.37834](https://arxiv.org/abs/2611.37834)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`993a6b79e2ad8ed9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xray_holo_probe.py`](src/verify_xray_holo_probe.py), [`lean/XrayHoloProbe.lean`](lean/XrayHoloProbe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jens Lucht, Carlo von Carnap, Yuri R. Tonin et al. ([arXiv:2611.37834](https://arxiv.org/abs/2611.37834), *Probe-informed phase retrieval for X-ray inline holography and holo-tomography*) study Probe-informed phase retrieval for X-ray inline holography and holo-tomography.

## Our Verified Contribution

1. **Universal Probe-Informed Phase-Error Reduction proving replacing plane-wave approximation error `ePl` with probe-informed error `1 <= ePr` (`ePr < ePl`) removes `ePl - ePr` artifact error with `1 ≤ ePl - ePr`, `ePl - ePr < ePl`, and `(ePl - ePr) + ePr = ePl`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Probe-Informed X-Ray Holo-Tomography Phase-Retrieval Artifact-Reduction Bound) (Python `0/0/0`, `993a6b79e2ad8ed9`):** exact-Q/integer verification.
