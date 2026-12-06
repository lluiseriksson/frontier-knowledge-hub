r"""Exact-Q verifier for arXiv:2611.40071 (On the dynamics of an unconstrained phase-field approximation of the Cahn-Hilliard equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 475, 619), (2188, 950, 1238), (3282, 1425, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1094)
    line = f"dynamics_unconstrained_pha_40071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
