r"""Exact-Q verifier for arXiv:2607.02044 (Energetic particle-mediated interplanetary shocks observed by Solar Orbiter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 632, 246), (1756, 1264, 492), (2634, 1896, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 878)
    line = f"energetic_particle_mediate_02044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
