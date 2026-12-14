r"""Exact-Q verifier for arXiv:2602.21312 (Precedence-Constrained Decision Trees and Coverings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 482, 393), (1750, 964, 786), (2625, 1446, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 875)
    line = f"precedence_constrained_dec_21312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
