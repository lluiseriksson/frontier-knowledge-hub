# Sweep #12933 — Baek-Devyatov (arXiv:2505.06705): Upper Bounds on Torsion Index of Half-Spin Groups (`arXiv:2505.06705`, Cycle #1156)

- **Date:** 2026-12-06
- **Paper:** *Upper Bounds on the Torsion Index of Half-Spin Groups*, `arXiv:2505.06705` (`math.AG`)
- **Contribution:** [#12070 — `contributions/2026-12-06_baek_devyatov_half_spin_torsion_index/NOTE.md`](../contributions/2026-12-06_baek_devyatov_half_spin_torsion_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12963` | **Lemma ID:** `LEM-2026-12-06-333316515`
- **Verification:** **CLEAN PASS** — verify_baek_devyatov_half_spin_torsion_index.py PASS 279/279 + BaekDevyatovHalfSpinTorsion.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `043f8d8129e86947a34bdae6ded8d97f42bd8f887fc21a6feb1af7fe4823b133`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Recomputed and verified Totaro's exact (n_0, m_0) sequence for 2<=s<=10 (matching paper's table through n_0=1449, m_0=5) and tau_2(Spin(2n)) up to n=1500.
Checked exact S_2(n choose 2) Lemma values yielding tau_2(HSpin(12))=2 and tau_2(HSpin(16))=6 plus all even n<=256 Main Theorem inequality regimes.
Formalized 20 constructive Lean 4.36.0 theorems proving popcount binary bounds on HSpin(12)/HSpin(16), n_0 minimality for s=2,3, and tau(Spin)<=tau(HSpin)<=tau(Spin)+3 inequalities.
