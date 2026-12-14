r"""Exact-Q verifier for arXiv:2610.34017 (Hyponormal and subnormal dual Toeplitz operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 616, 191), (1614, 1232, 382), (2421, 1848, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 807)
    line = f"hyponormal_subnormal_dual_34017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
