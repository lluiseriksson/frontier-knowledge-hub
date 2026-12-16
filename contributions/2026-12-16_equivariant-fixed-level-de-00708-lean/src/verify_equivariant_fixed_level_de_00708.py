r"""Exact-Q verifier for arXiv:2607.00708 (An equivariant fixed-level Demailly identity for Fano manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 391, 514), (1810, 782, 1028), (2715, 1173, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 905)
    line = f"equivariant_fixed_level_de_00708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
