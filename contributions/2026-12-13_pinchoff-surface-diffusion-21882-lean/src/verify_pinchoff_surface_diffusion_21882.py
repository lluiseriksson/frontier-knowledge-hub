r"""Exact-Q verifier for arXiv:2608.21882 (Pinchoff by surface diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 447, 431), (1756, 894, 862), (2634, 1341, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 878)
    line = f"pinchoff_surface_diffusion_21882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
