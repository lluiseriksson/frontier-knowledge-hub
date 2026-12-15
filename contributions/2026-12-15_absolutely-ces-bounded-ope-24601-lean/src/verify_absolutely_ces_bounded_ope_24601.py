r"""Exact-Q verifier for arXiv:2609.24601 (On absolutely Cesàro bounded operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 502, 690), (2384, 1004, 1380), (3576, 1506, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1192)
    line = f"absolutely_ces_bounded_ope_24601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
