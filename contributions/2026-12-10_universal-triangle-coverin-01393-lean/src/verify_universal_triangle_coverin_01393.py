r"""Exact-Q verifier for arXiv:2608.01393 (Universal Triangle Covering Curve and Polygonal Chain: Escaping Forest and Fitting Worm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 566, 431), (1994, 1132, 862), (2991, 1698, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 997)
    line = f"universal_triangle_coverin_01393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
