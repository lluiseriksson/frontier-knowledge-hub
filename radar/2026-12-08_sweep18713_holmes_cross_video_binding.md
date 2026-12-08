# Sweep #18713 — Typed Case-Dossier Evidence Scheduling & Cross-Video Tribunal Hard Gating (`arXiv:2612.09789`, Cycle #1596)

- **Date:** 2026-12-08
- **Paper:** *CLoVR-Bench & HOLMES: Cross-Video Case-Dossier Hypothesis Testing and Evidence Scheduling*, `arXiv:2612.09789` (`Long-Form Multimodal Video Reasoning & Evidence Scheduling (cs.CV, cs.AI)`)
- **Contribution:** [#17446 — `contributions/2026-12-08_holmes_cross_video_binding/NOTE.md`](../contributions/2026-12-08_holmes_cross_video_binding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18743` | **Lemma ID:** `LEM-2026-12-08-333316955`
- **Verification:** **CLEAN PASS** — python -W error verify_holmes_cross_video_binding.py -> CHECKS=40/40, OVERALL: ALL PASS; lean -DwarningAsError=true HolmesCrossVideoBinding.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `b13cb10b4812950d497838b6a26939723032d2a73d3bae9bf0373862b45c645f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational monotonicity and cost-doubling scaling verification of scheduling policy pi(omega) = Disc(s_k, H, D)*(1 + Debt(omega))/Cost(omega)
Exact typed Case Dossier deduplication D -> D^dagger preserving cross-video contradiction sets while rejecting inconsistent hypotheses under tribunal hard-gating
Exact CLoVR-Bench structural invariants (400 videos >= 30m, 2,000 QA pairs, 14 tasks, 36 subtasks) and accuracy lifts (+14.2 pp Qwen2.5-VL-7B, +10.5 pp Gemini-2.5-Pro)
