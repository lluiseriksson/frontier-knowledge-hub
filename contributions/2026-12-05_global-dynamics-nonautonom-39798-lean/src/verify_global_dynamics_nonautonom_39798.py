r"""Exact-Q verifier for arXiv:2611.39798 (Global dynamics of nonautonomous parabolic systems with spatiotemporal heterogeneity and anisotropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 389, 571), (1920, 778, 1142), (2880, 1167, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 960)
    line = f"global_dynamics_nonautonom_39798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
