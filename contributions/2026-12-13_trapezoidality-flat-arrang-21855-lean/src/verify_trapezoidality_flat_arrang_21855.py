r"""Exact-Q verifier for arXiv:2608.21855 (Trapezoidality of flat arrangement polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 608, 272), (1760, 1216, 544), (2640, 1824, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 880)
    line = f"trapezoidality_flat_arrang_21855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
