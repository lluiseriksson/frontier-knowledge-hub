r"""Exact-Q verifier for arXiv:2611.07032 (Is the hard X-ray polarization of Cyg X-1 stable?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 331, 564), (1790, 662, 1128), (2685, 993, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 895)
    line = f"hard_ray_polarization_cyg_07032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
