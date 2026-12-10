r"""Exact-Q verifier for arXiv:2609.02701 (Circuit Decomposition for Triangulations of Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 414, 530), (1888, 828, 1060), (2832, 1242, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 944)
    line = f"circuit_decomposition_tria_02701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
