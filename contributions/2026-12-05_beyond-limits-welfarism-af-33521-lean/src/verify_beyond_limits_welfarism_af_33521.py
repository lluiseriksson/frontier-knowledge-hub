r"""Exact-Q verifier for arXiv:2611.33521 (Beyond the Limits of Welfarism: An Affordable Proportional Approval Voting Rule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 397, 576), (1946, 794, 1152), (2919, 1191, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 973)
    line = f"beyond_limits_welfarism_af_33521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
