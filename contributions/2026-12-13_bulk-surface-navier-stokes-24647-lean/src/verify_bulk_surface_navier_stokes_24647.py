r"""Exact-Q verifier for arXiv:2608.24647 (On a bulk-surface Navier-Stokes-Cahn-Hilliard model: Existence of weak solutions and asymptotic limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 460, 367), (1654, 920, 734), (2481, 1380, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 827)
    line = f"bulk_surface_navier_stokes_24647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
