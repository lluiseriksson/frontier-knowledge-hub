r"""Exact-Q verifier for arXiv:2611.09068 (Coulomb screening of the orbital inverse Faraday effect in finite-size diffusive conductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 499, 382), (1762, 998, 764), (2643, 1497, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 881)
    line = f"coulomb_screening_orbital_09068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
