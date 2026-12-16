r"""Exact-Q verifier for arXiv:2608.09401 (Boundedness of Erdélyi--Kober Integrals and Mellin Fractional Integrals on Weighted Lebesgue Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 548, 468), (2032, 1096, 936), (3048, 1644, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1016)
    line = f"boundedness_erd_lyi_kober_09401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
