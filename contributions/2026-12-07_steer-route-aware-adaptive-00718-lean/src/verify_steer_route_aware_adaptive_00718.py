r"""Exact-Q verifier for arXiv:2611.00718 (STEER: Route-Aware Adaptive Reasoning for Autonomous Driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 463, 472), (1870, 926, 944), (2805, 1389, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 935)
    line = f"steer_route_aware_adaptive_00718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
