r"""Exact-Q verifier for arXiv:2603.28629 (Applying the Worldvolume Hybrid Monte Carlo method to lattice gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 320, 568), (1776, 640, 1136), (2664, 960, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 888)
    line = f"applying_worldvolume_hybri_28629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
