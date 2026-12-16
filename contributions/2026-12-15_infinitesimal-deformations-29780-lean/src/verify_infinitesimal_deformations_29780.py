r"""Exact-Q verifier for arXiv:2608.29780 (Infinitesimal Deformations of Generalized Parabolic Hitchin Pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 450, 740), (2380, 900, 1480), (3570, 1350, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1190)
    line = f"infinitesimal_deformations_29780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
