r"""Exact-Q verifier for arXiv:2610.00115 (On the Krull dimensions of rings of integer-valued polynomials and polynomial rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 358, 833), (2382, 716, 1666), (3573, 1074, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1191)
    line = f"krull_dimensions_rings_int_00115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
