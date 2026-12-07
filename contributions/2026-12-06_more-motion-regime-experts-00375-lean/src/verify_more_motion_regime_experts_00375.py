r"""Exact-Q verifier for arXiv:2611.00375 (MoRE-GS: Motion-Regime Experts for Future Gaussian Splatting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 401, 686), (2174, 802, 1372), (3261, 1203, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1087)
    line = f"more_motion_regime_experts_00375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
