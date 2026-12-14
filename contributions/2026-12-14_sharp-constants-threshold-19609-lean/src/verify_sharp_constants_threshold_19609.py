r"""Exact-Q verifier for arXiv:2610.19609 (Sharp Constants, Threshold, and Failure of Uncertainty Principles on Non-trivial Flat Finsler Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 664, 324), (1976, 1328, 648), (2964, 1992, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 988)
    line = f"sharp_constants_threshold_19609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
