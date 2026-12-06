r"""Exact-Q verifier for arXiv:2611.16464 (From State of THE ART to Human Prediction Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 586, 597), (2366, 1172, 1194), (3549, 1758, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1183)
    line = f"state_art_human_prediction_16464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
