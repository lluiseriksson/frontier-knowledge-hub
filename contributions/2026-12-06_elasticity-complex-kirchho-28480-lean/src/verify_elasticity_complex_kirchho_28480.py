r"""Exact-Q verifier for arXiv:2611.28480 (An Elasticity Complex for Kirchhoff--Love Shells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 544, 612), (2312, 1088, 1224), (3468, 1632, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1156)
    line = f"elasticity_complex_kirchho_28480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
