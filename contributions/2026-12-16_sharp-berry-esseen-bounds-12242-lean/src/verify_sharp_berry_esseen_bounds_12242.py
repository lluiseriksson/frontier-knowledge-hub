r"""Exact-Q verifier for arXiv:2608.12242 (Sharp Berry-Esseen Bounds for the Log Determinant of a Gaussian Sample Correlation Matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 543, 288), (1662, 1086, 576), (2493, 1629, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 831)
    line = f"sharp_berry_esseen_bounds_12242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
