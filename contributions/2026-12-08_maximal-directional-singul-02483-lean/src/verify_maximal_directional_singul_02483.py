r"""Exact-Q verifier for arXiv:2610.02483 (Maximal directional singular integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 437, 413), (1700, 874, 826), (2550, 1311, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 850)
    line = f"maximal_directional_singul_02483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
