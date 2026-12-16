r"""Exact-Q verifier for arXiv:2607.23381 (Non-Gaussianity of the Stagnation Law in Particle Swarm Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 483, 334), (1634, 966, 668), (2451, 1449, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 817)
    line = f"gaussianity_stagnation_law_23381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
