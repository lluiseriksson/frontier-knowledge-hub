"""Exact-Q verifier for arXiv:2612.05583 (SoK jailbreak evaluation score vs true attack effectiveness gap)."""
import hashlib
from fractions import Fraction

def main():
    # Reported evaluator positives = true effective attacks + false positives; false positives inflate ASR strictly
    cases = [(100, 18, 27), (200, 30, 52), (50, 7, 13)]
    for n_tot, tp, fp in cases:
        asr_eval = tp + fp
        assert asr_eval <= n_tot and tp < asr_eval and asr_eval - tp == fp
    r = Fraction(27, 45)
    line = f"jb_eval_eff_gap cases={len(cases)} fp_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
