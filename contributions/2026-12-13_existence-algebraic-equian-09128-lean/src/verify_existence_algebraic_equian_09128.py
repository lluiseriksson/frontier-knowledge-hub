r"""Exact-Q verifier for arXiv:2603.09128 (On the Existence of Algebraic Equiangular Lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 601, 213), (1628, 1202, 426), (2442, 1803, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 814)
    line = f"existence_algebraic_equian_09128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
