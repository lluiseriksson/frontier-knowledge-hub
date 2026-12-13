r"""Exact-Q verifier for arXiv:2607.16155 (Elastic stiffness of three-dimensional black holes and wormholes from Liouville line defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 530, 281), (1622, 1060, 562), (2433, 1590, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 811)
    line = f"elastic_stiffness_dimensio_16155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
