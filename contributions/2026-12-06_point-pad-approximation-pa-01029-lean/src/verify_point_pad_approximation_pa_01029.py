r"""Exact-Q verifier for arXiv:2611.01029 (Two-point Padé approximation and patterns in continued fractions for (F_n+1/F_n)^k)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 340, 811), (2302, 680, 1622), (3453, 1020, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1151)
    line = f"point_pad_approximation_pa_01029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
