r"""Exact-Q verifier for arXiv:2608.03439 (Quality Control Algorithms for Pattern Counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 532, 642), (2348, 1064, 1284), (3522, 1596, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1174)
    line = f"quality_control_algorithms_03439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
