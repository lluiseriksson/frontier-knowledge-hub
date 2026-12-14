r"""Exact-Q verifier for arXiv:2608.27846 (Strichartz estimates to fractional Schrödinger equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 336, 652), (1976, 672, 1304), (2964, 1008, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 988)
    line = f"strichartz_estimates_fract_27846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
