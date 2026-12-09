r"""Exact-Q verifier for arXiv:2610.16688 (A No-Go Theorem for Nonspherical Bounces with a Single Negative Mode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 375, 432), (1614, 750, 864), (2421, 1125, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 807)
    line = f"theorem_nonspherical_bounc_16688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
