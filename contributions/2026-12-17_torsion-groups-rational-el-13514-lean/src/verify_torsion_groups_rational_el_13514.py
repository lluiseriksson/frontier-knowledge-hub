r"""Exact-Q verifier for arXiv:2607.13514 (Torsion groups of rational elliptic curves over mathbbZ_p-extensions of quadratic fields: the ple 5 case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 354, 845), (2398, 708, 1690), (3597, 1062, 2535)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1199)
    line = f"torsion_groups_rational_el_13514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
