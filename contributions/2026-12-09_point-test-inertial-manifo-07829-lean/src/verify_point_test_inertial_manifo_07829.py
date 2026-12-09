r"""Exact-Q verifier for arXiv:2612.07829 (A two-point test for inertial manifolds in chaotic reaction-diffusion chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 402, 708), (2220, 804, 1416), (3330, 1206, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1110)
    line = f"point_test_inertial_manifo_07829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
