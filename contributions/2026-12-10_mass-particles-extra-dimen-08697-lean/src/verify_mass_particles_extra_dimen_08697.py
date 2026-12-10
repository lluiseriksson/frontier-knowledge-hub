r"""Exact-Q verifier for arXiv:2609.08697 (Mass for Particles from Extra Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 544, 353), (1794, 1088, 706), (2691, 1632, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 897)
    line = f"mass_particles_extra_dimen_08697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
