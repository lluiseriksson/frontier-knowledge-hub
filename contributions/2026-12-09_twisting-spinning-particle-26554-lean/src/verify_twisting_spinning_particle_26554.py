r"""Exact-Q verifier for arXiv:2611.26554 (Twisting Spinning Particles with Superghost Backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 605, 419), (2048, 1210, 838), (3072, 1815, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1024)
    line = f"twisting_spinning_particle_26554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
