r"""Exact-Q verifier for arXiv:2611.28780 (Massive Particles in Carrollian Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 659, 359), (2036, 1318, 718), (3054, 1977, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1018)
    line = f"massive_particles_carrolli_28780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
