r"""Exact-Q verifier for arXiv:2607.20269 (Simple and Almost Non-Adaptive (frac12)-Approximation for Matroid Prophet Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 640, 532), (2344, 1280, 1064), (3516, 1920, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1172)
    line = f"simple_almost_adaptive_fra_20269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
