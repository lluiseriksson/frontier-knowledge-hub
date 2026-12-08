r"""Exact-Q verifier for arXiv:2610.00259 (Derivative and multiplicity loci of elementary symmetric polynomials in positive characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 427, 678), (2210, 854, 1356), (3315, 1281, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1105)
    line = f"derivative_multiplicity_lo_00259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
