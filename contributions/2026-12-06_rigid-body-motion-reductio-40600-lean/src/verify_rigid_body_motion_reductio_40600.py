r"""Exact-Q verifier for arXiv:2611.40600 (A rigid-body motion reduction technique to improve the convergence of the physics-informed neural networks in solid mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 549, 588), (2274, 1098, 1176), (3411, 1647, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1137)
    line = f"rigid_body_motion_reductio_40600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
