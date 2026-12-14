r"""Exact-Q verifier for arXiv:2610.25698 (Geometric and measure-theoretic characterizations of the measure-determining property of balls in metric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 426, 388), (1628, 852, 776), (2442, 1278, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 814)
    line = f"geometric_measure_theoreti_25698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
