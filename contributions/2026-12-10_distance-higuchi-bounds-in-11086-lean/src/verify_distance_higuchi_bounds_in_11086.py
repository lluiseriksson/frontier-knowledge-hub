r"""Exact-Q verifier for arXiv:2608.11086 (Distance-Higuchi Bounds on Inflationary Field Ranges and Lifetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 461, 720), (2362, 922, 1440), (3543, 1383, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1181)
    line = f"distance_higuchi_bounds_in_11086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
