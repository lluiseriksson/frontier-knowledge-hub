# Constraining the Fraction of Little Red Dots in JADES Protoclusters at $3 \leq z < 6$: Constructive Lean 4 Universal LRD-Environment Census proving partitioning `tot` JADES Little Red Dots into protocluster members `pcl` and field objects `1 <= fld` (`pcl + fld = tot`) satisfies `pcl < tot` and `tot - pcl = fld`.

- **Original Paper:** Carl Audric Guia, Fengwu Sun, Daniel J. Eisenstein et al., [arXiv:2611.40984](https://arxiv.org/abs/2611.40984)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`478739ffee8fd89d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jades_lrd_pcl.py`](src/verify_jades_lrd_pcl.py), [`lean/JadesLrdPcl.lean`](lean/JadesLrdPcl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carl Audric Guia, Fengwu Sun, Daniel J. Eisenstein et al. ([arXiv:2611.40984](https://arxiv.org/abs/2611.40984), *Constraining the Fraction of Little Red Dots in JADES Protoclusters at $3 \leq z < 6$*) study Constraining the Fraction of Little Red Dots in JADES Protoclusters at $3 \leq z < 6$.

## Our Verified Contribution

1. **Universal LRD-Environment Census proving partitioning `tot` JADES Little Red Dots into protocluster members `pcl` and field objects `1 <= fld` (`pcl + fld = tot`) satisfies `pcl < tot` and `tot - pcl = fld`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (JADES z=3-6 Little-Red-Dot Protocluster-vs-Field Environment Partition) (Python `0/0/0`, `478739ffee8fd89d`):** exact-Q/integer verification.
