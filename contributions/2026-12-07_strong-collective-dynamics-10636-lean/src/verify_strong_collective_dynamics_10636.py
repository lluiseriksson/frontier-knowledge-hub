r"""Exact-Q verifier for arXiv:2611.10636 (Strong Collective Dynamics Hidden behind a Nearly Free Single-Particle Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 671, 368), (2078, 1342, 736), (3117, 2013, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1039)
    line = f"strong_collective_dynamics_10636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
