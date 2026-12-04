# DiffSAM: Differentiable Simulation with Slack-Enabled Artificial Muscles for Co-Designing Musculoskeletal Robots: Constructive Lean 4 Universal unilateral slack-muscle tension law proving clamped extension `max 0 (L - L0)` vanishes identically IFF the tendon is slack (`L <= L0`), and is strictly positive IFF stretched (`L0 < L`)

- **Original Paper:** Hiroaki Tanaka, Tomohiko Jimbo, Yoshihiro Mizuno, [arXiv:2612.00988](https://arxiv.org/abs/2612.00988)
- **Date (UTC):** 2026-12-04T04:50:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ffae18c8694bcc11`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diffsam_slack_musc.py`](src/verify_diffsam_slack_musc.py), [`lean/DiffsamSlackMusc.lean`](lean/DiffsamSlackMusc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiroaki Tanaka, Tomohiko Jimbo, Yoshihiro Mizuno ([arXiv:2612.00988](https://arxiv.org/abs/2612.00988), *DiffSAM: Differentiable Simulation with Slack-Enabled Artificial Muscles for Co-Designing Musculoskeletal Robots*) study DiffSAM: Differentiable Simulation with Slack-Enabled Artificial Muscles for Co-Designing Musculoskeletal Robots.

## Our Verified Contribution

1. **Universal unilateral slack-muscle tension law proving clamped extension `max 0 (L - L0)` vanishes identically IFF the tendon is slack (`L <= L0`), and is strictly positive IFF stretched (`L0 < L`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DiffSAM Slack-Enabled Artificial-Muscle Piecewise Tension Activation Equivalence) (Python `0/0/0`, `ffae18c8694bcc11`):** exact-Q/integer verification.
