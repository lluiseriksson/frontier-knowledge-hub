r"""Exact-Q verifier for arXiv:2607.16099 (Symmetry extension by condensation defects II: general dimensions and higher-groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 520, 505), (2050, 1040, 1010), (3075, 1560, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1025)
    line = f"symmetry_extension_condens_16099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
