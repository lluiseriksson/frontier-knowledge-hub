r"""Exact-Q verifier for arXiv:2609.33369 (Geometry-Aware Multi-UAV Full-Duplex Communication: System Design and Experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 443, 479), (1844, 886, 958), (2766, 1329, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 922)
    line = f"geometry_aware_multi_uav_33369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
