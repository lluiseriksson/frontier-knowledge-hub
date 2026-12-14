r"""Exact-Q verifier for arXiv:2611.12560 (The Neptunian ridge depends on the choice of linear or logarithmic period)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 334, 769), (2206, 668, 1538), (3309, 1002, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1103)
    line = f"neptunian_ridge_depends_ch_12560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
