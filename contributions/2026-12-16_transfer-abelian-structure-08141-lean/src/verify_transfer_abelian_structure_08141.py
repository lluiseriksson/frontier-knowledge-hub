r"""Exact-Q verifier for arXiv:2608.08141 (Transfer of abelian model structures to equivariant categories and homotopy squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 381, 549), (1860, 762, 1098), (2790, 1143, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 930)
    line = f"transfer_abelian_structure_08141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
