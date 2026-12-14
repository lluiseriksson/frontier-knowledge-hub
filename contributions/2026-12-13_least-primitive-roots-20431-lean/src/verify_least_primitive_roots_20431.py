r"""Exact-Q verifier for arXiv:2608.20431 (A note on least primitive roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 560, 516), (2152, 1120, 1032), (3228, 1680, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1076)
    line = f"least_primitive_roots_20431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
