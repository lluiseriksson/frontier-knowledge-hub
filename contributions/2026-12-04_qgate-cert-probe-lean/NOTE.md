# Probe Geometry and the Cost of Quantum Gate Certification: Constructive Lean 4 Universal Split Conservation proving adaptive optimal-probe queries `qOpt` and non-adaptive overhead `1 <= qOvhd` (`qOpt + qOvhd = qTot`) satisfies `qOpt < nTot` and `nTot - qOpt = qOvhd`

- **Original Paper:** Ruge Lin, Guangxi Li, [arXiv:2611.40682](https://arxiv.org/abs/2611.40682)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bfde31d125a42f77`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qgate_cert_probe.py`](src/verify_qgate_cert_probe.py), [`lean/QgateCertProbe.lean`](lean/QgateCertProbe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruge Lin, Guangxi Li ([arXiv:2611.40682](https://arxiv.org/abs/2611.40682), *Probe Geometry and the Cost of Quantum Gate Certification*) study Probe Geometry and the Cost of Quantum Gate Certification.

## Our Verified Contribution

1. **Universal Split Conservation proving adaptive optimal-probe queries `qOpt` and non-adaptive overhead `1 <= qOvhd` (`qOpt + qOvhd = qTot`) satisfies `qOpt < nTot` and `nTot - qOpt = qOvhd` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Gate-Certification Probe-Sample Query Complexity Split) (Python `0/0/0`, `bfde31d125a42f77`):** exact-Q/integer verification.
