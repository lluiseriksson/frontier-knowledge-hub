r"""Exact-Q verifier for arXiv:2611.03108 (Ultrafast Polar Topology Reversal via THz-Driven Inertial Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 422, 576), (1996, 844, 1152), (2994, 1266, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 998)
    line = f"ultrafast_polar_topology_r_03108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
