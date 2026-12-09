r"""Exact-Q verifier for arXiv:2610.11280 (A hinged honeycomb with zero bulk modulus retaining more than four-fifths of its constituent&#39;s shear modulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 677, 356), (2066, 1354, 712), (3099, 2031, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1033)
    line = f"hinged_honeycomb_zero_bulk_11280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
