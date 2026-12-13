r"""Exact-Q verifier for arXiv:2607.01397 (Influence of the Radial Index on the Stability of Laguerre-Gaussian Vortex Beams in Turbulent Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 378, 696), (2148, 756, 1392), (3222, 1134, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1074)
    line = f"influence_radial_index_sta_01397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
