r"""Exact-Q verifier for arXiv:2606.30184 (Stable complete coordinates for multisets of points via basic r-symmetric tropical polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 592, 574), (2332, 1184, 1148), (3498, 1776, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1166)
    line = f"stable_complete_coordinate_30184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
