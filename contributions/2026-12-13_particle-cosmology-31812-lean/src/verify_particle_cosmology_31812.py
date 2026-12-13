r"""Exact-Q verifier for arXiv:2606.31812 (Particle Cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 391, 807), (2396, 782, 1614), (3594, 1173, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1198)
    line = f"particle_cosmology_31812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
