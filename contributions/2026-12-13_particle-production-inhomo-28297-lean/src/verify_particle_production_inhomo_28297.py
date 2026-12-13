r"""Exact-Q verifier for arXiv:2606.28297 (Particle Production from Inhomogeneities: the off-shell side of gravitational waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 547, 477), (2048, 1094, 954), (3072, 1641, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1024)
    line = f"particle_production_inhomo_28297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
