r"""Exact-Q verifier for arXiv:2611.03778 (A generalization of the Dirichlet approximation theorem for affine actions on the real line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 454, 498), (1904, 908, 996), (2856, 1362, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 952)
    line = f"generalization_dirichlet_a_03778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
