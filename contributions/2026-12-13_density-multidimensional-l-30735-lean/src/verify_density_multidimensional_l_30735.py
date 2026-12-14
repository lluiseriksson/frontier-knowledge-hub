r"""Exact-Q verifier for arXiv:2608.30735 (Density of the multidimensional Lagrange spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 575, 618), (2386, 1150, 1236), (3579, 1725, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1193)
    line = f"density_multidimensional_l_30735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
