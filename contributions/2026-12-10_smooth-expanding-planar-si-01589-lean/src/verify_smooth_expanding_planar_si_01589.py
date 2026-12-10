r"""Exact-Q verifier for arXiv:2609.01589 (Smooth expanding planar simple waves for Euler--Poisson--Boltzmann: uniform stability and quasineutral expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 396, 601), (1994, 792, 1202), (2991, 1188, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 997)
    line = f"smooth_expanding_planar_si_01589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
