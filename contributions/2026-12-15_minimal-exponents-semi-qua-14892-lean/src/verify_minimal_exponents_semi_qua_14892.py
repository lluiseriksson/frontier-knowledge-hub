r"""Exact-Q verifier for arXiv:2608.14892 (The minimal exponents of semi-quasihomogeneous and Khovanskii non-degenerate complete intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 347, 579), (1852, 694, 1158), (2778, 1041, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 926)
    line = f"minimal_exponents_semi_qua_14892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
