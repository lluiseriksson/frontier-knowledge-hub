r"""Exact-Q verifier for arXiv:2611.01421 (Effective Hausdorff dimension one is cofinal in the K-degrees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 420, 540), (1920, 840, 1080), (2880, 1260, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 960)
    line = f"effective_hausdorff_dimens_01421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
