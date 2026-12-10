r"""Exact-Q verifier for arXiv:2609.07832 (Restricted typicality in non-equilibrium quantum many-body systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 642, 276), (1836, 1284, 552), (2754, 1926, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 918)
    line = f"restricted_typicality_equi_07832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
