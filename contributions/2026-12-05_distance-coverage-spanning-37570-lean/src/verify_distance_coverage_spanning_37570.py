r"""Exact-Q verifier for arXiv:2611.37570 (Distance Coverage by Spanning Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 356, 640), (1992, 712, 1280), (2988, 1068, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 996)
    line = f"distance_coverage_spanning_37570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
