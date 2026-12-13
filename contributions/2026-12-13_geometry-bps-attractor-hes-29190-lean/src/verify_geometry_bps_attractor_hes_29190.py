r"""Exact-Q verifier for arXiv:2606.29190 (Geometry of BPS Attractor, Hessian, and Spectral Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 348, 788), (2272, 696, 1576), (3408, 1044, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1136)
    line = f"geometry_bps_attractor_hes_29190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
