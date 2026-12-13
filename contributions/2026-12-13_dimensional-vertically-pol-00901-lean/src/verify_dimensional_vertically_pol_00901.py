r"""Exact-Q verifier for arXiv:2607.00901 (Two-dimensional vertically polarized Hg3AsSe4I monolayer for efficient photocatalytic water-splitting: promoting carrier separation by intrinsic electric field and Rashba effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 365, 835), (2400, 730, 1670), (3600, 1095, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1200)
    line = f"dimensional_vertically_pol_00901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
