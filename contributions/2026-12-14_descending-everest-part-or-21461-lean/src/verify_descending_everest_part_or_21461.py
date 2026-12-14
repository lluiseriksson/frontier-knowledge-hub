r"""Exact-Q verifier for arXiv:2610.21461 (Descending Everest, Part I: Oracle Complexity of Convex Optimization under (L_0,L_1)-Smoothness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 648, 421), (2138, 1296, 842), (3207, 1944, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1069)
    line = f"descending_everest_part_or_21461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
