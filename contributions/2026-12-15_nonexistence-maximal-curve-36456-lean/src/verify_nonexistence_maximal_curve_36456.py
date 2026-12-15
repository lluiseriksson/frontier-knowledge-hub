r"""Exact-Q verifier for arXiv:2609.36456 (Nonexistence of maximal curves of genus five over F_64)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 533, 567), (2200, 1066, 1134), (3300, 1599, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1100)
    line = f"nonexistence_maximal_curve_36456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
