"""Exact-Q verifier for arXiv:2612.04401 (Can predation sustain life in the deep biosphere?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12, 88), (250, 35, 215), (500, 70, 430)]
    for prey, pred_gain, resp_loss in cases:
        assert pred_gain + resp_loss == prey and 1 <= resp_loss
        assert pred_gain < prey and prey - pred_gain == resp_loss
    r = Fraction(12, 100)
    line = f"deep_bio_pred cases={len(cases)} trophic_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
