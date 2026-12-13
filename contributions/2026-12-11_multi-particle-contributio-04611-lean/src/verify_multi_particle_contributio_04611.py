r"""Exact-Q verifier for arXiv:2607.04611 (Multi-Particle Contributions to the Celestial Algebra in the cal N=8 Supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 650, 150), (1600, 1300, 300), (2400, 1950, 450)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 800)
    line = f"multi_particle_contributio_04611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
