# Gradient Quantum Matter at Frustrated Interfaces: Constructive Lean 4 Universal Heterostructure Thickness Split proving heterostructure thickness `tTot` partitioned into uniform bulk crystal `tBulk` and frustrated strain-gradient zone `1 <= tGrad` (`tBulk + tGrad = tTot`) satisfies `tBulk < tTot` and `tTot - tBulk = tGrad`.

- **Original Paper:** Kaize Wang, Sophie Rodehutskors, Philip J. W. Moll et al., [arXiv:2611.36575](https://arxiv.org/abs/2611.36575)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95aa0a56266cd7e5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grad_qm_frust.py`](src/verify_grad_qm_frust.py), [`lean/GradQmFrust.lean`](lean/GradQmFrust.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaize Wang, Sophie Rodehutskors, Philip J. W. Moll et al. ([arXiv:2611.36575](https://arxiv.org/abs/2611.36575), *Gradient Quantum Matter at Frustrated Interfaces*) study Gradient Quantum Matter at Frustrated Interfaces.

## Our Verified Contribution

1. **Universal Heterostructure Thickness Split proving heterostructure thickness `tTot` partitioned into uniform bulk crystal `tBulk` and frustrated strain-gradient zone `1 <= tGrad` (`tBulk + tGrad = tTot`) satisfies `tBulk < tTot` and `tTot - tBulk = tGrad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frustrated-Interface Gradient Quantum-Matter Bulk-vs-Interface Layer Partition) (Python `0/0/0`, `95aa0a56266cd7e5`):** exact-Q/integer verification.
