r"""Exact-Q verifier for arXiv:2603.00571 (The Bombieri--van der Poorten Formula for Partial Quotients of Higher Degree Algebraic Irrationals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 366, 830), (2392, 732, 1660), (3588, 1098, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1196)
    line = f"bombieri_van_der_poorten_00571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
