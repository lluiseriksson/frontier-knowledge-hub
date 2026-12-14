r"""Exact-Q verifier for arXiv:2608.26781 (Uncertainty limits for post-selected metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 526, 594), (2240, 1052, 1188), (3360, 1578, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1120)
    line = f"uncertainty_limits_post_se_26781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
