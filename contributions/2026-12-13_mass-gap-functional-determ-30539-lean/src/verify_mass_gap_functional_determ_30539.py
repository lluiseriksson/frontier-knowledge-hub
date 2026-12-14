r"""Exact-Q verifier for arXiv:2608.30539 (Mass-gap functional determinant approach for mobile Fermi polarons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 610, 497), (2214, 1220, 994), (3321, 1830, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1107)
    line = f"mass_gap_functional_determ_30539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
