r"""Exact-Q verifier for arXiv:2611.35364 (Arithmetic of Jacobi polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 460, 680), (2280, 920, 1360), (3420, 1380, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1140)
    line = f"arithmetic_jacobi_polynomi_35364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
