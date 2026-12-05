# Sweep #9817 — Coleman Isomorphisms in Syntomic, Prismatic & Motivically Filtered THH (`arXiv:2609.05252`, Cycle #710)

- **Date:** 2026-12-05
- **Paper:** *Coleman Isomorphisms in Syntomic Cohomology and THH*, `arXiv:2609.05252` (`p-adic Hodge Theory, Syntomic Cohomology & Cyclotomic THH (Iwasawa)`)
- **Contribution:** [#9433 — `contributions/2026-12-05_coleman_syntomic_thh/NOTE.md`](../contributions/2026-12-05_coleman_syntomic_thh/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9847` | **Lemma ID:** `LEM-2026-12-05-333316069`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_coleman_syntomic_thh.py`, `-W error`, 64 exact Coleman-tau/cyclotomic-norm/Nygaard-shift checks, sha256 `197174d36adc0ae46be9a51f215bc9d96812741840930b3df4f1d4ececea8d10`) + Lean 4.36.0 (`ColemanSyntomicThh.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `197174d36adc0ae46be9a51f215bc9d96812741840930b3df4f1d4ececea8d10`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Motivic `THH` Coleman theorem (`Theorem mainthm::desc_of_limit_of_THH_of_cyc`): expresses `lim_n Fil_mot^{>= *} THH(X_n)^_p` via `M_Iw = lim_tau S_ev[[q-1]]^{triv}`, shifting filtration weight by `*-1` with `(1+pZ_p)^x`-equivariance.
- Higher prismatic, syntomic & de Rham Coleman isomorphisms (`Corollaries maincor::limit_of_prismatic_coh`, `higher_coleman_iso`, `limit_of_de_rham_coh`): computes `lim_n Z_p(r)^syn(X_n)` for all weights `r`, specializing at `r = 1`, `X = Spf Z_p[zeta_p]` directly to classical Coleman (`Remark rmk::recover_coleman_from_thm`).
- Regular finite locally free trace maps (`Theorem mainthm::prismatic_trace`): constructs functorial `F`-gauge trace `tr_f^syn(E)` satisfying `tr_f o unit = deg f * id` and matching étale realization traces.
