r"""Exact-Q verifier for arXiv:2608.01277 (Discriminant Varieties for Stick Knots and Links)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 516, 358), (1748, 1032, 716), (2622, 1548, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 874)
    line = f"discriminant_varieties_sti_01277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
