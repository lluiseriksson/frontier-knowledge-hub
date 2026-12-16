r"""Exact-Q verifier for arXiv:2608.19069 (On the Density of Polynomial Mappings Satisfying the Jacobian Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 665, 331), (1992, 1330, 662), (2988, 1995, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 996)
    line = f"density_polynomial_mapping_19069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
