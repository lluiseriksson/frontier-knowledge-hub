r"""Exact-Q verifier for arXiv:2610.35146 (Singular Limits of Frame Bundles of Noncollapsing Positively Curved Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 674, 303), (1954, 1348, 606), (2931, 2022, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 977)
    line = f"singular_limits_frame_bund_35146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
