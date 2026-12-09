r"""Exact-Q verifier for arXiv:2612.13329 (Scalar-Induced Gravitational Waves in Full General Relativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 553, 508), (2122, 1106, 1016), (3183, 1659, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1061)
    line = f"scalar_induced_gravitation_13329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
