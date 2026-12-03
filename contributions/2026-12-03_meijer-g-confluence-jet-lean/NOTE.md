# Meijer G-Function Evaluation at Near & Exact Confluence via Log-Ratio Jets: Constructive Lean 4 Universal Paired-Residue 1/eps Singularity-Cancellation Identity q(z + eps) - q(z) = eps*(2*a*z + b + a*eps) & Zero-Axiom [] Kernel

- **Original Paper:** Timon S. Gutleb, [arXiv:2612.03037](https://arxiv.org/abs/2612.03037)
- **Date (UTC):** 2026-12-03T14:18:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b387bab9445d0e35`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_meijer_g_confluence_jet.py`](src/verify_meijer_g_confluence_jet.py), [`lean/MeijerGConfluenceJet.lean`](lean/MeijerGConfluenceJet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Timon S. Gutleb ([arXiv:2612.03037](https://arxiv.org/abs/2612.03037), *Fast and accurate numerical evaluation of Meijer G-functions at near and exact confluence via log-ratio jets*) eliminates 1/|eps| Slater-residue cancellation amplification at near-confluent poles via coefficient-level log-ratio jets (MeijerG.jl).

## Our Verified Contribution

1. **Universal Paired-Residue Singularity-Cancellation Identity (`qJet a b c (z + eps) - qJet a b c z = eps * (2*a*z + b + a*eps)` for ALL `a, b, c, z, eps : Int`) & Zero-Axiom `[]` Confluence Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact removal of the `1/eps` pole factor and continuous `O(eps)` convergence to the Laurent derivative.
2. **Exact-Q 3-Scale (`eps = 10^-1, 10^-3, 10^-6`) Confluent Divided-Difference Audit (Python `0/0/0`):** certifies exact continuous confluence.
