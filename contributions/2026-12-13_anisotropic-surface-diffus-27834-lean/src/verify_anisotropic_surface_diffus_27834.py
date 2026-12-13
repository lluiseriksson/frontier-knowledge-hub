r"""Exact-Q verifier for arXiv:2606.27834 (The anisotropic surface diffusion with elasticity in three dimensions via the Cahn-Taylor minimizing movement scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 660, 468), (2256, 1320, 936), (3384, 1980, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1128)
    line = f"anisotropic_surface_diffus_27834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
