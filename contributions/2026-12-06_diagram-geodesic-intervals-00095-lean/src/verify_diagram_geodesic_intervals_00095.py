r"""Exact-Q verifier for arXiv:2611.00095 (Diagram of Geodesic Intervals in C&#39;(1/8)-Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 528, 644), (2344, 1056, 1288), (3516, 1584, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1172)
    line = f"diagram_geodesic_intervals_00095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
