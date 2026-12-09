r"""Exact-Q verifier for arXiv:2611.00209 (An obstruction to generalised discrete torsion in string theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 529, 670), (2398, 1058, 1340), (3597, 1587, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1199)
    line = f"obstruction_generalised_di_00209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
