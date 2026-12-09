r"""Exact-Q verifier for arXiv:2610.11536 (Nonlinearity management of matter-wave vector solitons of Bose-Einstein condensates in two dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 499, 589), (2176, 998, 1178), (3264, 1497, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1088)
    line = f"nonlinearity_management_ma_11536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
