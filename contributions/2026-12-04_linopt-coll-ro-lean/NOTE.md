# Modular linear-optics collision model for quantum readout: Constructive Lean 4 Universal Probe-Photon Conservation proving injected linear-optics ancilla photons `nTot` split into information-carrying detected photons `nDet` and lost/uncollected modes `1 <= nLoss` (`nDet + nLoss = nTot`) satisfies `nDet < nTot` and `nTot - nDet = nLoss`.

- **Original Paper:** Tanay Shardul Gangan, Archak Purkayastha, [arXiv:2611.37862](https://arxiv.org/abs/2611.37862)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b8a3ad860bf54fa9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_linopt_coll_ro.py`](src/verify_linopt_coll_ro.py), [`lean/LinoptCollRo.lean`](lean/LinoptCollRo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tanay Shardul Gangan, Archak Purkayastha ([arXiv:2611.37862](https://arxiv.org/abs/2611.37862), *Modular linear-optics collision model for quantum readout*) study Modular linear-optics collision model for quantum readout.

## Our Verified Contribution

1. **Universal Probe-Photon Conservation proving injected linear-optics ancilla photons `nTot` split into information-carrying detected photons `nDet` and lost/uncollected modes `1 <= nLoss` (`nDet + nLoss = nTot`) satisfies `nDet < nTot` and `nTot - nDet = nLoss`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Modular Linear-Optics Collision-Model Quantum-Readout Photon-Budget Conservation) (Python `0/0/0`, `b8a3ad860bf54fa9`):** exact-Q/integer verification.
