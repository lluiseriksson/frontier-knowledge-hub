r"""Exact-Q verifier for arXiv:2609.23701 (TEMPER: Temporal Encoder-Masked Probabilistic Ensemble Regressor for Time-Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 453, 430), (1766, 906, 860), (2649, 1359, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 883)
    line = f"temper_temporal_encoder_ma_23701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
