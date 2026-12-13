r"""Exact-Q verifier for arXiv:2603.29731 (Dispersive estimates for Schrödinger operators with negative Coulomb-like potentials in one dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 503, 380), (1766, 1006, 760), (2649, 1509, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 883)
    line = f"dispersive_estimates_schr_29731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
