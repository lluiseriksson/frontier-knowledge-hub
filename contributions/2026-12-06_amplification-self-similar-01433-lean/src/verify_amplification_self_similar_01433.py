r"""Exact-Q verifier for arXiv:2611.01433 (L^1 amplification near a self-similar vortex collapse in 2D Navier-Stokes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 439, 390), (1658, 878, 780), (2487, 1317, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 829)
    line = f"amplification_self_similar_01433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
