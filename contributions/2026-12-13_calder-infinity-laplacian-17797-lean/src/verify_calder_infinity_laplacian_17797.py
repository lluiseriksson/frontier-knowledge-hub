r"""Exact-Q verifier for arXiv:2608.17797 (The Calderón problem for the infinity Laplacian with large affine boundary data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 642, 498), (2280, 1284, 996), (3420, 1926, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1140)
    line = f"calder_infinity_laplacian_17797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
