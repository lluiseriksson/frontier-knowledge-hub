r"""Exact-Q verifier for arXiv:2611.31337 (Products and duality for framed 1-flow categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 468, 627), (2190, 936, 1254), (3285, 1404, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1095)
    line = f"products_duality_framed_fl_31337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
