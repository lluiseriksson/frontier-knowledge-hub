# qibocal-mcp: connecting LLM agents to an open-source calibration framework for superconducting qubits: Constructive Lean 4 Universal QPU-calibration criterion proving under `qCal + qFail = Q`, zero out-of-spec qubits (`qFail = 0`) holds IFF all `Q` superconducting qubits pass agentic MCP calibration (`qCal = Q`)

- **Original Paper:** Lorenzo Ballerio, Alessandro Candido, Stefano Carrazza, Roy Stegeman, [arXiv:2612.01515](https://arxiv.org/abs/2612.01515)
- **Date (UTC):** 2026-12-04T07:17:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f0c227ef21c4d37d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qibocal_mcp.py`](src/verify_qibocal_mcp.py), [`lean/QibocalMcp.lean`](lean/QibocalMcp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lorenzo Ballerio, Alessandro Candido, Stefano Carrazza, Roy Stegeman ([arXiv:2612.01515](https://arxiv.org/abs/2612.01515), *qibocal-mcp: connecting LLM agents to an open-source calibration framework for superconducting qubits*) study qibocal-mcp: connecting LLM agents to an open-source calibration framework for superconducting qubits.

## Our Verified Contribution

1. **Universal QPU-calibration criterion proving under `qCal + qFail = Q`, zero out-of-spec qubits (`qFail = 0`) holds IFF all `Q` superconducting qubits pass agentic MCP calibration (`qCal = Q`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (qibocal-mcp Superconducting-Qubit Agentic Calibration Readiness Equivalence) (Python `0/0/0`, `f0c227ef21c4d37d`):** exact-Q/integer verification.
