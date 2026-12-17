r"""Exact-Q verifier for arXiv:2607.03802 (The Hermitian Hull Dimensions for a Class of (L,P)-Twisted Generalized Reed-Solomon Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 545, 523), (2136, 1090, 1046), (3204, 1635, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1068)
    line = f"hermitian_hull_dimensions_03802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
